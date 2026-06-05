from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import time

app = Flask(__name__, static_folder='.')
CORS(app)

# ─── IBM Token Cache ──────────────────────────────────────────────────────────
token_cache = {"token": None, "expiry": 0}

def get_ibm_token(api_key):
    if token_cache["token"] and time.time() < token_cache["expiry"]:
        return token_cache["token"]
    res = requests.post(
        "https://iam.cloud.ibm.com/identity/token",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data=f"grant_type=urn:ibm:params:oauth:grant-type:apikey&apikey={api_key}"
    )
    res.raise_for_status()
    data = res.json()
    token_cache["token"] = data["access_token"]
    token_cache["expiry"] = time.time() + data["expires_in"] - 60
    return token_cache["token"]

# ─── Routes ───────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/plan', methods=['POST'])
def plan_trip():
    try:
        body       = request.json
        api_key    = body.get('api_key', '').strip()
        project_id = body.get('project_id', '').strip()
        region     = body.get('region', 'us-south')
        model      = body.get('model', 'ibm/granite-3-8b-instruct')
        messages   = body.get('messages', [])

        if not api_key or not project_id:
            return jsonify({"error": "API Key and Project ID required"}), 400

        # Build prompt from messages
        system_msg = next((m['content'] for m in messages if m['role'] == 'system'), '')
        user_msg   = next((m['content'] for m in reversed(messages) if m['role'] == 'user'), '')
        prompt     = f"{system_msg}\n\nUser: {user_msg}\n\nAssistant:"

        token = get_ibm_token(api_key)

        # Use text/generation API (works on Lite plan)
        endpoint = f"https://{region}.ml.cloud.ibm.com/ml/v1/text/generation?version=2023-05-29"

        payload = {
            "model_id": model,
            "project_id": project_id,
            "input": prompt,
            "parameters": {
                "decoding_method": "greedy",
                "max_new_tokens": 2000,
                "min_new_tokens": 50,
                "repetition_penalty": 1.1
            }
        }

        response = requests.post(
            endpoint,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            json=payload,
            timeout=60
        )

        if not response.ok:
            err = response.json() if response.content else {}
            msg = err.get('errors', [{}])[0].get('message', response.text)
            return jsonify({"error": f"IBM API Error {response.status_code}: {msg}"}), response.status_code

        data  = response.json()
        reply = data.get('results', [{}])[0].get('generated_text', 'No response received.')

        return jsonify({"reply": reply})

    except requests.exceptions.Timeout:
        return jsonify({"error": "Request timed out. Try again."}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Cannot connect to IBM. Check internet."}), 503
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "WanderMind backend is running ✅"})

if __name__ == '__main__':
    print("🚀 WanderMind Backend starting...")
    print("📡 Open http://localhost:5000 in your browser")
    app.run(debug=True, port=5000)

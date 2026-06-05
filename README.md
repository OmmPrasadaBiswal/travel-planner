# ✈️ WanderMind — AI Travel Planner Agent

> **AICTE IBM SkillsBuild 2026 | Problem Statement No. 5 — Travel Planner Agent**

---

## 📌 Project Overview

**WanderMind** is an AI-powered Travel Planner Agent built using **IBM watsonx.ai** and the **IBM Granite** language model. It helps users plan complete, personalized travel itineraries by simply describing their trip in natural language.

Users can input their destination, budget, duration, and travel style — and WanderMind generates a detailed day-by-day itinerary, accommodation suggestions, food recommendations, budget breakdown, and travel tips — all powered by IBM Granite AI.

---

## 🎯 Problem Statement

**PS No. 5 — Travel Planner Agent**

> A Travel Planner Agent is an AI-powered assistant that helps users plan trips efficiently and intelligently. It uses real-time data to suggest destinations, build itineraries, and recommend transport and accommodation options. By understanding user preferences, budgets, and constraints, it tailors personalized travel plans.

---

## 🛠️ Tech Stack

| Technology | Usage |
|-----------|-------|
| **IBM watsonx.ai** | AI Platform |
| **IBM Granite 3 · 8B Instruct** | Language Model |
| **Python 3** | Backend Language |
| **Flask** | Web Framework |
| **Flask-CORS** | Cross-Origin Handling |
| **HTML / CSS / JS** | Frontend |

---

## ✨ Features

- 🗺️ **AI-Powered Itinerary** — Complete day-by-day travel plan
- 💰 **Budget Breakdown** — Flights, hotels, food, activities in INR
- 🏨 **Accommodation Suggestions** — Budget-appropriate options
- 🍜 **Food Recommendations** — Local dishes and restaurants
- 🚗 **Transportation Guide** — How to reach and move around
- 💬 **Follow-up Questions** — Ask anything about your trip
- 📜 **Trip History** — View recent travel plans
- 🌙 **Beautiful Dark UI** — Starfield animated background

---

## 📁 Project Structure

```
WanderMind/
│
├── app.py              ← Flask Backend (Python)
├── index.html          ← Frontend (HTML/CSS/JS)
├── app.json            ← Project Metadata
├── requirements.txt    ← Python Dependencies
├── README.md           ← Project Documentation
└── screenshots/
    ├── home.png        ← Home / Configuration Page
    └── result.png      ← Generated Travel Plan Output
```

---

## ⚙️ How to Run

### Prerequisites
- Python 3.x installed
- IBM Cloud account (free)
- IBM watsonx.ai project with Granite model access

### Step 1 — Install Dependencies
```bash
pip install flask flask-cors requests
```

### Step 2 — Start Backend
```bash
python app.py
```

### Step 3 — Open in Browser
```
http://localhost:5000
```

### Step 4 — Configure IBM Credentials
- Enter your **IBM Cloud API Key**
- Enter your **watsonx.ai Project ID**
- Select **Region**: US South (Dallas)
- Select **Model**: Granite 3 · 8B Instruct

### Step 5 — Plan Your Trip!
Describe your trip and click **"Generate My Travel Plan"** ✅

---

## 🖥️ Screenshots

### 🏠 Home Page — IBM watsonx Configuration

![WanderMind Home Page](screenshots/home.png)

> Users enter their IBM API Key, Project ID, and describe their trip in natural language. Quick suggestion chips help users get started instantly.

---

### 🗺️ Generated Travel Plan Output

![WanderMind Travel Plan Output](screenshots/result.png)

> WanderMind generates a complete day-by-day itinerary with estimated costs, activities, and destination images — all powered by IBM Granite AI.

---

## 🔑 Getting IBM Credentials

### API Key:
1. Go to `cloud.ibm.com/iam/apikeys`
2. Click **"Create"**
3. Copy the API Key

### Project ID:
1. Go to `dataplatform.cloud.ibm.com`
2. Open your watsonx.ai project
3. Go to **Manage → General**
4. Copy the **Project ID**

---

## 🏗️ Architecture

```
User (Browser)
      ↓
Frontend (index.html)
      ↓ HTTP POST /api/plan
Flask Backend (app.py)
      ↓ IBM IAM Token
IBM watsonx.ai API
      ↓ IBM Granite 3-8B
AI Generated Itinerary
      ↓
User sees Travel Plan ✅
```

**Why Flask Backend?**
- Solves CORS restrictions (browser can't directly call IBM IAM)
- Secure token caching & management
- Server-side API calls

---

## 💡 Sample Prompts

```
"Plan a 5-day trip to Goa for 2 people with ₹30,000 budget"
"7 days in Japan, budget ₹1.5L, love food and culture"
"Family trip to Rajasthan 5 days, 4 people, moderate budget"
"Solo backpacking Europe 15 days, budget traveler"
"Weekend trip to Manali from Delhi"
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/health` | Check backend status |
| `POST` | `/api/plan` | Generate AI travel plan |

### POST `/api/plan` — Request Body
```json
{
  "api_key": "your-ibm-cloud-api-key",
  "project_id": "your-watsonx-project-id",
  "region": "us-south",
  "model": "ibm/granite-3-8b-instruct",
  "messages": [
    { "role": "system", "content": "You are a travel planner..." },
    { "role": "user", "content": "Plan a 4-day Goa trip..." }
  ]
}
```

---

## 👨‍💻 Developed By

**AICTE IBM SkillsBuild Internship 2026**
- Problem Statement: No. 5 — Travel Planner Agent
- Technology: IBM Cloud Lite + IBM Granite (Mandatory)
- Platform: IBM watsonx.ai

---

## 📄 License

This project is developed as part of **AICTE IBM SkillsBuild 2026** internship program.

---

*Powered by IBM watsonx.ai · Granite Model · Built with ❤️*

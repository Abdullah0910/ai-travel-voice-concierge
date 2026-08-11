## 📸 Project Preview
<img width="848" height="464" alt="Screenshot 2026-08-11 052209" src="https://github.com/user-attachments/assets/241f3bda-dd49-4ae0-88d9-a66e8db1a00a" />
<img width="680" height="464" alt="Screenshot 2026-08-11 052219" src="https://github.com/user-attachments/assets/ac3cdec8-306f-4573-8ad2-615ba99fcab7" />
<img width="530" height="446" alt="Screenshot 2026-08-11 052224" src="https://github.com/user-attachments/assets/cf7ff51c-9c5d-471f-97ea-2915298191dc" />

## Logs
<img width="932" height="511" alt="Screenshot 2026-08-11 025212" src="https://github.com/user-attachments/assets/22df3886-b01d-4130-a516-8c52540f1ee4" />

## Backend API
<img width="960" height="600" alt="Screenshot 2026-08-11 052243" src="https://github.com/user-attachments/assets/9c2e539e-d582-46b9-adbb-66385ccefde9" />
<img width="884" height="464" alt="Screenshot 2026-08-11 052307" src="https://github.com/user-attachments/assets/163257fc-9173-47ac-a679-dbbacc574dbc" />
<img width="899" height="497" alt="Screenshot 2026-08-11 052332" src="https://github.com/user-attachments/assets/a9dd212f-2f41-488e-b7e5-71e6fd444646" />

# ✈️ AI Travel Voice Concierge

> **An AI-powered travel assistant that listens, understands, plans, remembers, and speaks back.**

AI Travel Voice Concierge is a full-stack AI travel planning application that lets users describe their dream trip using natural language or voice. The application uses **Google Gemini** to understand travel requirements and generate personalized itineraries, **ElevenLabs** to provide natural AI voice responses, and **Firebase** to securely store saved trips.

---

## 🌍 What It Does

Tell the assistant something like:

> 🎙️ *"I want to plan a five-day trip to Kyoto with a budget of ₹80,000. I love food, temples, and traditional Japanese culture."*

The system understands the request and can generate a personalized itinerary containing:

* 📍 Destination
* 📅 Number of days
* 💰 Estimated budget
* 🍜 Interests
* 🏯 Cultural experiences
* 🗓️ Daily activities
* 💵 Estimated daily costs
* 💡 Travel tips

The assistant can then **speak the response back to the user** using ElevenLabs.

---

## ✨ Features

### 🎙️ AI Voice Concierge

Interact with the application using natural language and voice.

### 🤖 Gemini-Powered Travel Planning

Google Gemini analyzes travel preferences and generates personalized itineraries.

### 🔊 Natural AI Voice

ElevenLabs converts AI responses into natural-sounding speech.

### 🗺️ Personalized Itineraries

Plans are generated based on:

* Destination
* Trip duration
* Budget
* Interests
* Travel style

### 💾 Save Trips

Users can save generated itineraries to Firebase and retrieve them later using a unique trip ID.

### 💰 Budget Estimation

The backend provides destination-based budget estimates.

### 🌐 REST API

FastAPI provides a clean API layer connecting the React frontend with the AI services.

### 📱 Responsive Interface

Modern React interface designed for an easy travel-planning experience.

---

# 🏗️ Architecture

```text
                         ┌─────────────────────┐
                         │       User          │
                         │   🎙️ Voice / Text   │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │   React Frontend    │
                         │      Vite + UI      │
                         └──────────┬──────────┘
                                    │
                                    ▼
                         ┌─────────────────────┐
                         │     FastAPI         │
                         │     Backend         │
                         └──────────┬──────────┘
                                    │
               ┌────────────────────┼────────────────────┐
               │                    │                    │
               ▼                    ▼                    ▼
        ┌─────────────┐      ┌─────────────┐      ┌─────────────┐
        │   Gemini    │      │ ElevenLabs  │      │  Firebase   │
        │     AI      │      │     TTS     │      │  Firestore  │
        └─────────────┘      └─────────────┘      └─────────────┘
               │                    │                    │
               ▼                    ▼                    ▼
        Travel planning       AI Voice              Saved Trips
```

---

# 🧰 Tech Stack

| Layer       | Technology                          |
| ----------- | ----------------------------------- |
| Frontend    | React + Vite                        |
| Backend     | FastAPI                             |
| AI          | Google Gemini                       |
| Voice       | ElevenLabs                          |
| Database    | Firebase / Firestore                |
| API         | REST                                |
| Language    | Python + JavaScript                 |
| Validation  | Pydantic                            |
| Development | Uvicorn                             |
| Environment | Python virtual environment + `.env` |

---

# 📁 Project Structure

```text
ai-travel-voice-concierge/
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── gemini_service.py
│   ├── voice_service.py
│   ├── firebase_service.py
│   ├── budget_tools.py
│   ├── travel_tools.py
│   ├── requirements.txt
│   ├── .env
│   └── firebase-service-account.json
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

> 🔐 API keys and Firebase credentials are excluded from GitHub using `.gitignore`.

---

# 🚀 Getting Started

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-travel-voice-concierge.git
cd ai-travel-voice-concierge
```

---

## 2. Backend Setup

Navigate to the backend:

```bash
cd backend
```

Create a virtual environment:

### Windows

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

---

## 3. Configure Environment Variables

Create:

```text
backend/.env
```

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
ELEVENLABS_API_KEY=your_elevenlabs_api_key
```

Never commit this file to GitHub.

---

## 4. Configure Firebase

Place your Firebase service account file inside:

```text
backend/
```

Example:

```text
firebase-service-account.json
```

Make sure the file is included in `.gitignore`.

---

## 5. Start the Backend

From the `backend` directory:

```powershell
uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 🎨 Frontend Setup

Open another terminal.

Navigate to:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Start the development server:

```powershell
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:5173
```

---

# 🔌 API Endpoints

| Method | Endpoint                           | Description                           |
| ------ | ---------------------------------- | ------------------------------------- |
| GET    | `/`                                | API status                            |
| GET    | `/health`                          | Health check                          |
| GET    | `/api/destinations/{destination}`  | Destination information               |
| GET    | `/api/budget/{destination}/{days}` | Budget estimate                       |
| POST   | `/api/voice/parse`                 | Parse natural-language travel request |
| POST   | `/api/itinerary`                   | Generate AI itinerary                 |
| POST   | `/api/trips`                       | Save itinerary                        |
| GET    | `/api/trips/{trip_id}`             | Retrieve saved trip                   |
| POST   | `/api/voice/speak`                 | Convert AI response to speech         |

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 🧠 Example Voice Request

### User

```text
I want to plan a five day trip to Kyoto with a budget
of 80000. I love food, temples and traditional Japanese culture.
```

### AI extracts

```json
{
  "destination": "Kyoto",
  "days": 5,
  "budget": 80000,
  "interests": [
    "food",
    "temples",
    "traditional Japanese culture"
  ],
  "travel_style": "comfortable"
}
```

Gemini then generates the itinerary.

---

# 🔊 Voice Pipeline

The voice interaction follows this flow:

```text
🎙️ User speaks
       ↓
Speech recognition
       ↓
Travel request extraction
       ↓
Google Gemini
       ↓
Personalized itinerary
       ↓
ElevenLabs Text-to-Speech
       ↓
🔊 AI speaks back
```

The backend returns ElevenLabs-generated audio as:

```text
audio/mpeg
```

The React frontend converts the response into an audio Blob and plays it through the browser.

---

# 💾 Saved Trip Example

A saved trip receives a unique ID:

```text
DTDXN47JpY01kKJd7SdX
```

It can then be retrieved through:

```text
GET /api/trips/{trip_id}
```

Example response:

```json
{
  "success": true,
  "trip": {
    "trip_id": "DTDXN47JpY01kKJd7SdX",
    "customer_name": "Mr. X",
    "itinerary": {
      "destination": "Toronto",
      "estimated_total_cost": 92000
    }
  }
}
```

---

# 🛡️ Security

This project uses environment variables for API credentials.

Sensitive files should never be committed:

```text
.env
firebase-service-account*.json
```

The root `.gitignore` protects these files.

**Never expose your Gemini, ElevenLabs, or Firebase credentials publicly.**

---

# 🧪 Current Status

| Feature                         | Status       |
| ------------------------------- | ------------ |
| React frontend                  | ✅            |
| FastAPI backend                 | ✅            |
| Gemini itinerary generation     | ✅            |
| Natural-language travel parsing | ✅            |
| Firebase trip storage           | ✅            |
| Trip retrieval                  | ✅            |
| Budget estimation               | ✅            |
| ElevenLabs TTS                  | ✅            |
| Browser audio playback          | ✅            |
| Voice concierge workflow        | 🚧 Improving |

---

# 🔮 Future Improvements

* 🎤 Browser-native speech recognition
* 🗣️ Fully conversational voice interaction
* 🧭 Real-time maps and directions
* ✈️ Flight search integration
* 🏨 Hotel search and recommendations
* 🌦️ Live weather information
* 💱 Real-time currency conversion
* 📍 Location-aware recommendations
* 👤 User authentication
* 🧳 Multi-trip dashboard
* 📱 Mobile application
* 🌎 Multi-language voice support

---

# 💡 Why I Built This

Travel planning often requires switching between multiple applications for destinations, budgets, activities, reservations, and trip notes.

This project explores how **generative AI and voice interfaces can bring those pieces together into one conversational travel experience**.

Instead of filling out complicated forms, users can simply tell the assistant what they want.

> **Speak naturally. Get a personalized trip. Save it. Hear it back.**

---

# 👨‍💻 Author

**Abdullah Khan**

Diploma in Computer Engineering
AI • QA • Cloud • Full-Stack Development

---

## ⭐ If you find this project interesting

Feel free to explore the code, open an issue, or build on top of it.

**Made with React, FastAPI, Gemini, ElevenLabs, and Firebase.** ✈️

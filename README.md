# 🎓 PrepGenius AI - The Strict AI Interview Coach

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95-green)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-Run_%26_Firestore-red)
![Gemini](https://img.shields.io/badge/AI-Gemini_2.5_Flash-purple)

## 🚀 Live Demo
**[Click here to try the Live App] (https://prepgenius-991904254040.us-central1.run.app/)**

---

## 💡 The Problem
Technical interviews are broken.
- **Mock interviews are expensive:** Private coaching costs $100+ per hour.
- **Generic practice is ineffective:** LeetCode doesn't teach you *how* to communicate your thought process.
- **Lack of feedback:** Candidates often get rejected without knowing *why*.

## 🛠️ The Solution
**PrepGenius AI** is a real-time, serverless interview simulator that doesn't just chat—it **evaluates**.
Unlike friendly chatbots, PrepGenius acts as a **"Strict Technical Interviewer"**. It generates context-aware questions based on your specific Tech Stack and Experience Level, then grades your answers on a 1-10 scale with actionable feedback.

---

## ✨ Key Features
* **Dynamic Difficulty Engine:**
    * *Junior Candidate:* Questions focus on syntax, definitions, and basic logic.
    * *Senior Candidate:* Questions focus on architectural patterns, scalability, and trade-offs.
* **Strict Grading Rubric:** The AI is prompted to penalize vague answers, mirroring real-world interview standards.
* **Real-Time Feedback:** Evaluations are processed in parallel using `asyncio`, delivering results in <3 seconds.
* **Performance Tracking:** Every interview session (scores, Q&A, skills) is saved to **Google Firestore** for analytics.

---

## 🏗️ Architecture
This project is built as a cloud-native microservice on Google Cloud Platform.

* **Frontend:** HTML5 / Jinja2 (Server-Side Rendering)
* **Backend:** FastAPI (Python)
* **AI Model:** Google Gemini 2.5 Flash (via API)
* **Database:** Google Cloud Firestore (NoSQL)
* **Deployment:** Google Cloud Run (Serverless container)

---

## 📂 Folder Structure
PREPGENIUS-AI/
│
├── app/
│   ├── main.py              # FastAPI entry point & routes
│   ├── gemini_client.py     # AI Logic & Prompt Engineering
│   └── firestore_client.py  # Database connection logic
│
├── templates/
│   └── index.html           # UI with Loading Spinners & Dynamic Forms
│
├── requirements.txt         # Python dependencies
├── Dockerfile               # Container instructions for Cloud Run
└── README.md                # Documentation

---

## 🚀 How to Run Locally

1. **Clone the repo**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/PrepGenius-AI.git](https://github.com/YOUR_USERNAME/PrepGenius-AI.git)
   cd PrepGenius-AI
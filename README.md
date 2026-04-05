# TextToFrench-AI
LinguaChain is an AI-powered language translation app built using **LangChain**, **Groq**, **FastAPI**, and **Streamlit**. It translates any text into French instantly using the Gemma2 LLM model running on Groq's ultra-fast inference engine.

---

## Features
- ⚡ Super fast translation powered by **Groq**
- 🤖 Uses **Gemma2-9b-it** Large Language Model
- 🔗 Built with **LangChain Expression Language (LCEL)**
- 🌐 REST API backend using **FastAPI + LangServe**
- 🎨 Clean UI built with **Streamlit**

---

## Tech Stack

| Technology | Purpose |
|---|---|
| LangChain | LLM orchestration |
| Groq | Fast LLM inference |
| Gemma2-9b-it | Language model |
| FastAPI | Backend API server |
| LangServe | API routes for chains |
| Streamlit | Frontend UI |
| Python | Core language |

---

## 📁 Project Structure

```
LinguaChain/
├── serve.py          # FastAPI backend server
├── client.py         # Streamlit frontend
├── .env              # API keys (never push this!)
├── requirements.txt  # Dependencies
└── README.md         # Project documentation
```

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/LinguaChain.git
cd LinguaChain
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API Key
Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free API key from: https://console.groq.com

---

## Running the App

### Terminal 1 — Start the backend:
```bash
python serve.py
```
You should see:
```
INFO: Uvicorn running on http://127.0.0.1:8000
```

### Terminal 2 — Start the frontend:
```bash
streamlit run client.py
```

### Open in browser:
```
http://localhost:8501
```

---

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/chain/invoke` | POST | Translate text to French |
| `/chain/playground` | GET | LangServe Playground UI |
| `/docs` | GET | FastAPI Swagger Docs |

---

## Demo

> Enter any text in English → Get instant French translation!

**Example:**
- Input: `Hello, how are you?`
- Output: `Bonjour, comment allez-vous?`

---

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Your Groq API key from console.groq.com |

 Never push your `.env` file to GitHub!

---

## Requirements
- Python 3.10+
- Groq API Key (free at console.groq.com)

---

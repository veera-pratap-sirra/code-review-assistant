🚀 Code Review Assistant

AI-powered automated code review tool built with FastAPI, Groq Llama 3.1, and a clean HTML/JS frontend.

Upload a source file → Backend analyzes the code using an LLM → You get:

A summary

Detailed issues (style, readability, performance, architecture, bugs)

Suggested improvements

Score breakdown

Clean formatted review UI

⭐ Features

Upload any source code file (Python, C++, Java, etc.)

Automatic LLM-based code review

Extracted structured JSON

Clean formatted UI output

Error handling for invalid files

Fast & lightweight – no frameworks in frontend

Uses Groq (llama-3.1-8b-instant) for speed

🛠️ Tech Stack
Backend

FastAPI

Uvicorn

Groq Python SDK

python-dotenv

Model

llama-3.1-8b-instant (Groq)

Frontend

HTML

Vanilla JavaScript (Fetch API)

CSS

📁 Project Structure
CodeReviewer/
│
├── backend/
│   ├── main.py
│   ├── prompts.py
│
├── frontend/
│   ├── index.html
│   ├── upload.js
│   ├── style.css
│
├── .env
├── .gitignore
├── README.md
└── .venv/

⚙️ Backend Installation & Run Guide
1. Create a virtual environment
python -m venv .venv

2. Activate it

Windows (PowerShell):

.\.venv\Scripts\activate

3. Install dependencies
pip install fastapi uvicorn groq python-dotenv

4. Add Groq API Key

Create a .env file in the project root:

GROQ_API_KEY=your_groq_api_key_here

5. Run the backend
python -m uvicorn backend.main:app --reload --port 8000


Backend URL:
http://127.0.0.1:8000

Health check:
http://127.0.0.1:8000/health

🖥️ Frontend Usage

Run a simple local server:

cd frontend
python -m http.server 5500


Open in browser:

👉 http://127.0.0.1:5500

Upload your code file → see results instantly.

📡 API Endpoint (POST /review)
Form-data fields
Key	Type	Description
file	File	Source code file
language	Optional text	e.g., python, cpp, java
Sample Response
{
  "filename": "example.cpp",
  "raw_review": "...",
  "parsed_review": {
    "summary": "",
    "issues": [],
    "suggestions": [],
    "score": {}
  }
}

✨ Future Improvements

Multi-file project support

Syntax highlighting in UI

Automatic patch suggestions

Export reviews as PDF

Dark mode
Dark mode UI

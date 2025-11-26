Code Review Assistant

A LLM-powered code review system built using FastAPI, Groq Llama 3.1, and a lightweight HTML/JS frontend.

🚀 Overview

Upload a source code file → backend sends it to LLM → returns:

Summary

Issues (style, readability, performance, architecture)

Suggestions

Score breakdown

Formatted human-readable review

All displayed neatly in the frontend UI.

🛠 Tech Stack
Backend

FastAPI

Uvicorn

Groq Python SDK

python-dotenv

Model

llama-3.1-8b-instant (Groq)

Frontend

HTML

JavaScript (Fetch API)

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

⚙️ Installation & Running (Backend)
1. Create virtual environment
python -m venv .venv

2. Activate it

PowerShell:

.\.venv\Scripts\activate

3. Install dependencies
pip install fastapi uvicorn groq python-dotenv

4. Add your Groq API key

Create .env in project root:

GROQ_API_KEY=your_groq_api_key_here

5. Start backend
python -m uvicorn backend.main:app --reload --port 8000


Backend URL:
http://127.0.0.1:8000

Health check:
http://127.0.0.1:8000/health

🖥️ Running the Frontend

Inside frontend/:

python -m http.server 5500


Open browser:

http://127.0.0.1:5500

📡 API Endpoint
POST /review

Form-data:

Key	Type	Description
file	File	Source file to analyze
language	Optional text	e.g., python, cpp
Sample response
{
  "filename": "example.cpp",
  "raw_review": "...raw LLM output...",
  "parsed_review": {
    "summary": "",
    "issues": [],
    "suggestions": [],
    "score": {}
  }
}

✨ Features

✔ Upload any source code file
✔ LLM-based code review
✔ Structured JSON output
✔ Beautiful formatted review
✔ Works offline except LLM call
✔ Full error handling

📦 Future Improvements

Multi-file review

Syntax highlighting

AI-powered auto-fixes

Export to PDF

Dark mode UI
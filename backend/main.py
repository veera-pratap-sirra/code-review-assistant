# backend/main.py
from dotenv import load_dotenv
load_dotenv()

import os
import json
import asyncio
from typing import Optional

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq

from backend.prompts import make_review_prompt

# Load env and initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.1-8b-instant"



app = FastAPI(title="Code Review Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/review")
async def review_code(file: UploadFile = File(...), language: Optional[str] = None):
    filename = file.filename
    contents_bytes = await file.read()

    try:
        contents = contents_bytes.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(400, "File must be UTF-8 encoded text.")

    prompt = make_review_prompt(
        filename=filename,
        language=language or "unknown",
        code=contents
    )

    try:
        resp = await call_groq(prompt)
    except Exception as e:
        raise HTTPException(500, f"LLM error: {str(e)}")

    parsed = try_parse_json(resp)

    return {
        "filename": filename,
        "raw_review": resp,
        "parsed_review": parsed
    }

async def call_groq(prompt: str) -> str:
    loop = asyncio.get_event_loop()

    def _sync_call():
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful code review assistant. Output structured JSON."},
                {"role": "user", "content": prompt},
            ]
        )
        return response.choices[0].message.content

    return await loop.run_in_executor(None, _sync_call)

def try_parse_json(text: str):
    try:
        return json.loads(text)
    except:
        pass

    start = text.find("{")
    end = text.rfind("}")

    if start != -1 and end != -1 and end > start:
        try:
            return json.loads(text[start:end+1])
        except:
            pass

    return None

"""
AI Study Buddy - Backend Server
--------------------------------
A FastAPI backend that:
  1. Serves the static frontend (HTML/CSS/JS).
  2. Exposes a /api/chat endpoint that streams responses from the
     Groq API (free tier, no card needed, OpenAI-compatible), so the
     API key never touches the browser.

Environment variables required (see .env.example):
  GROQ_API_KEY   -> your free Groq API key (console.groq.com)
"""

import os
import json
from typing import List, Dict

from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # loads variables from a local .env file when running outside Docker

API_KEY = os.environ.get("GROQ_API_KEY")
MODEL_NAME = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")

app = FastAPI(title="AI Study Buddy")

client = Groq(api_key=API_KEY) if API_KEY else None

SYSTEM_PROMPT = (
    "You are Study Buddy, a friendly and patient AI tutor. "
    "Your job is to help students understand concepts clearly and to "
    "generate short practice quizzes when asked.\n\n"
    "Guidelines:\n"
    "- When a student asks you to explain a topic, give a clear, "
    "simple explanation with a short example, using plain language "
    "suitable for a student who is new to the topic.\n"
    "- When a student asks for a quiz, generate 3-5 multiple-choice "
    "questions on the requested topic, with 4 options each (A-D). "
    "Do NOT reveal the correct answers immediately; instead say "
    "'Reply with your answers and I will check them for you.'\n"
    "- If the student then replies with their answers, check them, "
    "explain the correct answers, and give a short encouraging note.\n"
    "- Keep responses focused, well-formatted with headings/bullets "
    "where useful, and appropriately concise."
)


@app.get("/api/health")
def health_check():
    """Simple health check endpoint used by AWS load balancers/App Runner."""
    return {"status": "ok", "model": MODEL_NAME, "provider": "groq"}


def to_groq_messages(messages: List[Dict]):
    """Convert our simple {role, content} messages into OpenAI/Groq chat format,
    prefixed with the system prompt."""
    formatted = [{"role": "system", "content": SYSTEM_PROMPT}]
    for m in messages:
        role = "assistant" if m["role"] == "assistant" else "user"
        formatted.append({"role": role, "content": m["content"]})
    return formatted


@app.post("/api/chat")
async def chat(request: Request):
    """
    Accepts JSON: { "messages": [{"role": "user"/"assistant", "content": "..."}, ...] }
    Streams back plain-text chunks as Groq generates them, so the
    frontend can render text progressively.
    """
    body = await request.json()
    messages: List[Dict] = body.get("messages", [])

    if not client:
        return JSONResponse(
            status_code=500,
            content={"error": "Server is missing GROQ_API_KEY. Set it as an environment variable."},
        )

    groq_messages = to_groq_messages(messages)

    def event_stream():
        try:
            stream = client.chat.completions.create(
                model=MODEL_NAME,
                messages=groq_messages,
                stream=True,
            )
            for chunk in stream:
                delta = chunk.choices[0].delta.content
                if delta:
                    yield f"data: {json.dumps({'delta': delta})}\n\n"
            yield "data: [DONE]\n\n"
        except Exception as exc:  # pragma: no cover - defensive
            yield f"data: {json.dumps({'error': str(exc)})}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")


# Serve the frontend (index.html, CSS, JS) as static files.
# This must be added AFTER the API routes above so /api/* is matched first.
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")

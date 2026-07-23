---
title: "Project Report — Study Buddy"
author: "[Your Name Here]"
date: "[Submission Date]"
geometry: margin=1in
fontsize: 11pt
---

# Project Report: Study Buddy — AI Tutor Web App

## 1. Application Overview and Tech Stack

Study Buddy is a full-stack AI web application that acts as a
conversational study assistant: it explains concepts in simple language
and generates short quizzes on demand, checking the student's answers.

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, vanilla JavaScript (single-page chat UI) |
| Backend | Python, FastAPI, Uvicorn |
| AI Model | Llama 3.3 70B (`llama-3.3-70b-versatile`) via Groq, free-tier streaming API |
| Containerization | Docker (single-stage `python:3.11-slim` image) |
| Deployment | AWS App Runner, public HTTPS URL |
| Secrets management | Environment variables (`GROQ_API_KEY`), `.env` excluded via `.gitignore` |

## 2. Prompting Strategy and Frameworks Used

The application itself is powered by a single, carefully written
**system prompt** that defines the AI's persona and behaviour rules
(tutor persona, quiz format, answer-checking behaviour) — this is the
core piece of prompt engineering in the product.

Separately, while *building* the app using an AI-assisted ("vibe
coding") workflow, the following prompts were used to generate and
refine the code:

- *"Write a FastAPI endpoint that streams Groq's response back to the
  browser using server-sent events, without exposing the API key to the
  frontend."*
- *"Design a system prompt for a friendly AI tutor persona that can both
  explain concepts simply and generate short multiple-choice quizzes,
  without giving away answers immediately."*
- *"Write a minimal, responsive single-page chat UI in HTML/CSS/JS that
  reads a fetch stream and renders text progressively like a typing
  effect."*
- *"Write a Dockerfile for a FastAPI app that reads the PORT from an
  environment variable, suitable for AWS App Runner."*

**[Add 2–3 more prompts you personally used/iterated on, along with a
short note on what you changed after seeing the first output — this
shows your own prompt-engineering judgement, which the rubric scores
separately.]**

## 3. Phase-by-Phase Development Summary

| Phase | What was done |
|---|---|
| 1. Concept & planning | Chose the "AI tutor / quiz" concept, defined target user and core features |
| 2. Backend | Built FastAPI server, wired up Groq streaming API, added a health-check endpoint |
| 3. Frontend | Built a responsive single-page chat UI with a typing/streaming effect |
| 4. Local testing | Ran the app locally with `uvicorn`, tested explanations and quiz flows |
| 5. Containerization | Wrote the Dockerfile, tested the app running fully inside Docker |
| 6. Cloud deployment | Pushed the image to AWS (ECR + App Runner), configured environment variables, obtained a public HTTPS URL |
| 7. Final testing | Verified the live URL on both desktop and mobile browsers before submission |

**[Replace/expand this table with your own actual timeline, including
dates if your course expects them.]**

## 4. Application Architecture

```
Browser (HTML/CSS/JS)
     │  POST /api/chat  { messages: [...] }
     ▼
FastAPI backend (Uvicorn, inside Docker container)
     │  reads GROQ_API_KEY from environment variable
     ▼
Groq API (Llama 3.3 70B, OpenAI-compatible chat completions endpoint)
     │  tokens generated one at a time
     ▼
Backend re-streams tokens to browser (text/event-stream)
     ▼
Frontend appends each chunk to the chat bubble in real time
```

The frontend never contacts the Groq API directly — every request
goes through the FastAPI backend, which is the only place that holds
the API key. This keeps the key out of browser dev tools, page source,
and version control.

## 5. Challenges Encountered and How They Were Resolved

- **Keeping the API key secure while still streaming responses fast:**
  resolved by moving all Groq API calls to the backend and using
  `StreamingResponse` in FastAPI so the frontend only ever talks to our
  own `/api/chat` endpoint.
- **Getting text to appear progressively instead of all at once:**
  resolved by using Groq's streaming API on the backend and a
  chunked `text/event-stream` response that the frontend reads with a
  `ReadableStream` reader, appending each chunk to the chat bubble.
- **Google Gemini's free tier returning a hard `429 RESOURCE_EXHAUSTED`
  quota error (limit: 0) on a fresh account:** switched the AI provider
  from Gemini to Groq, whose free tier is more reliable for this use
  case. Since the backend already isolated all model calls behind a
  single `/api/chat` endpoint, only `main.py` and the environment
  variables needed to change — the frontend was untouched.
- **Making sure the container listens on the port AWS expects:**
  resolved by reading the `PORT` environment variable inside the
  Dockerfile's `CMD`, instead of hardcoding port 8000, since App Runner
  can assign a different port.

**[Add at least one or two challenges you personally ran into while
deploying — e.g. an AWS permissions error, a CORS issue, an environment
variable typo — and how you debugged and fixed it. This section is
weighted for genuine reflection, so your own real hiccups matter more
than a clean narrative.]**

## 6. Key Learnings and Reflection

- Building an AI-powered app is as much about **backend plumbing**
  (keeping keys secure, streaming responses, containerizing correctly)
  as it is about the AI prompt itself.
- A good system prompt can turn a general-purpose model into a
  focused, reliable feature (here, a tutor that reliably formats
  quizzes and withholds answers until asked).
- Deploying to the cloud surfaces practical concerns — environment
  variables, port configuration, cost/budget alerts — that don't show
  up at all when an app "just works" on localhost.

**[Write 2–4 sentences in your own voice about what you personally
found interesting, difficult, or surprising while building and
deploying this — this is the part evaluators read most closely for
originality.]**

## Live Application URL
`[Paste your AWS App Runner URL here]`

# Study Buddy — AI Tutor Web App

A full-stack AI web app: FastAPI backend + streaming Groq API (Llama)
integration + a simple, responsive chat frontend. Built for the "Vibe
Coding: Building & Deploying an AI Web Application on AWS" project.

## 1. Run it locally (test before deploying)

```bash
cd study-buddy
cp .env.example .env
# now edit .env and paste your real GROQ_API_KEY
# (get a FREE key, no credit card needed, at https://console.groq.com)

pip install -r app/requirements.txt
uvicorn app.main:app --reload --port 8000
```

Open http://localhost:8000 in your browser.

## 2. Run it with Docker (this is what AWS will actually run)

```bash
docker build -t study-buddy .
docker run -p 8000:8000 --env-file .env study-buddy
```

Open http://localhost:8000 — if this works, your container is ready for AWS.

## 3. Push code to GitHub

```bash
git init
git add .
git commit -m "Study Buddy: AI tutor app (FastAPI + Groq + Docker)"
git branch -M main
git remote add origin <your-empty-github-repo-url>
git push -u origin main
```

`.env` will NOT be pushed because it's in `.gitignore` — that's correct, it
should never go to GitHub.

## 4. Deploy to AWS App Runner (easiest option, free-tier friendly)

1. Log in to the **AWS Console** → search for **"App Runner"** → **Create service**.
2. **Source**: choose **Container registry** → **Amazon ECR** (simplest path):
   - Locally, push your Docker image to ECR:
     ```bash
     aws ecr create-repository --repository-name study-buddy
     aws ecr get-login-password --region <your-region> | docker login --username AWS --password-stdin <account-id>.dkr.ecr.<your-region>.amazonaws.com
     docker tag study-buddy:latest <account-id>.dkr.ecr.<your-region>.amazonaws.com/study-buddy:latest
     docker push <account-id>.dkr.ecr.<your-region>.amazonaws.com/study-buddy:latest
     ```
   - In App Runner, pick that ECR image.
   - *(Alternative: choose "Source code repository" and connect your GitHub repo directly — App Runner can build the Dockerfile for you, no ECR needed.)*
3. **Deployment settings**: Automatic deployment = optional; port = `8000`.
4. **Environment variables**: add
   - `GROQ_API_KEY` = your real free Groq key
   - `GROQ_MODEL` = `llama-3.3-70b-versatile`
   (This is exactly how the key stays out of your code/frontend — App Runner injects it at runtime.)
5. **Service size**: pick the smallest instance (1 vCPU / 2 GB) — free-tier eligible for light use.
6. Click **Create & deploy**. In a few minutes you'll get a public URL like:
   `https://xxxxxxxxxx.us-east-1.awsapprunner.com`
7. Open that URL — this is the link you paste into your Concept Note and Project Report.

### Cost awareness
- Set an **AWS Budget alert** (Billing → Budgets → Create budget) for something
  small like $2–5 so you get emailed if costs creep up.
- Stop/delete the App Runner service after submission/evaluation if you don't
  need it running continuously.

## 5. Architecture (for your Project Report)

```
Browser (index.html + JS)
     │  fetch('/api/chat')  — user's messages, no API key here
     ▼
FastAPI backend (app/main.py)
     │  reads GROQ_API_KEY from environment variable (never hardcoded)
     ▼
Groq API (Llama model)  ──streams──▶  backend  ──streams (SSE-style chunks)──▶  browser
```

- Frontend never talks to Groq directly — this is what keeps the key secure.
- The backend streams tokens back to the browser as they're generated
  (`text/event-stream`), which is why text appears progressively instead of
  all at once.
- Docker packages backend + frontend together as one deployable image; AWS
  App Runner runs that image and exposes it over HTTPS automatically.

## 6. Sample prompts used while building this (for your Report's "Prompting strategy" section)

- *"Write a FastAPI endpoint that streams an LLM's response back to the
  browser using server-sent events, without exposing the API key to the
  frontend."*
- *"Design a system prompt for a friendly AI tutor persona that can both
  explain concepts simply and generate short multiple-choice quizzes."*
- *"Write a minimal, responsive single-page chat UI in HTML/CSS/JS that
  reads a fetch stream and renders text progressively like a typing effect."*
- *"Write a Dockerfile for a FastAPI app that reads the PORT from an
  environment variable, suitable for AWS App Runner."*

Feel free to actually re-run these prompts yourself (in Claude, ChatGPT, or
your own vibe-coding tool) and paste your own screenshots/outputs into the
report — that's the "documentation of your own thinking" the assignment asks for.

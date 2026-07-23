---
title: "Project Concept Note"
author: "[Your Name Here]"
date: "[Submission Date]"
geometry: margin=1in
fontsize: 11pt
---

# Project Concept Note

**Project Title / Application Name:** Study Buddy — an AI Tutor & Quiz Generator

## Problem Statement / Objective
Students often need quick, clear explanations of concepts and a way to
self-test their understanding, but don't always have a tutor available on
demand. Study Buddy addresses this by giving students an AI-powered
assistant that can explain any topic in simple language and generate
short practice quizzes, available any time through a web browser.

## Target User and Use Case
- **Target user:** School and college students studying independently,
  who want quick concept clarification or self-assessment.
- **Use case:** A student pastes or types a topic (e.g. "explain
  photosynthesis" or "quiz me on world capitals") and receives either a
  simplified explanation or a short multiple-choice quiz, with the AI
  checking their answers afterward.

## LLM Model and API Used
- **Model:** Llama 3.3 70B (`llama-3.3-70b-versatile`), accessed via the
  free tier of the Groq API (no billing required).
- **Integration:** Backend (FastAPI) calls the Groq API with streaming
  enabled, using a system prompt that defines the "Study Buddy"
  tutor persona.

## Key Features of the Application
1. Conversational chat interface — ask about any topic in plain English.
2. Concept explanations in simple, example-driven language.
3. On-demand quiz generation (3–5 multiple-choice questions per topic).
4. Automatic answer-checking with encouraging feedback.
5. Streaming responses — text appears progressively, not all at once.
6. Fully responsive UI — usable on both desktop and mobile browsers.

## Expected User Experience and Outcomes
A student opens the app, types a question or topic, and sees Study
Buddy's response build up in real time, much like a real tutor typing
back. For quizzes, the student can reply with their answers in the same
chat and immediately get corrected with explanations — turning a
one-way explanation tool into a light, interactive study session.

## Live Application URL
`[Paste your AWS App Runner URL here after deployment]`

# --- Study Buddy: single-stage Docker build ---
FROM python:3.11-slim

WORKDIR /code

# Install dependencies first (better layer caching)
COPY app/requirements.txt /code/app/requirements.txt
RUN pip install --no-cache-dir -r /code/app/requirements.txt

# Copy the rest of the application
COPY app /code/app

# AWS App Runner / most platforms expect the app to listen on $PORT (default 8000 locally)
ENV PORT=8000
EXPOSE 8000

CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]

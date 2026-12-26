# Personal AI

A local-first AI chat application running on your Mac. Everything stays on your machine: the FastAPI backend talks to Ollama locally, and the browser interface talks only to the backend.

## Prerequisites

- **Ollama** running locally on `http://localhost:11434` with the `llama3.1:8b` model pulled
- **Python 3.14** virtual environment already set up in `backend/.venv`

## How to start the app

1. Make sure the **Ollama** app is running on your Mac.
2. Open Terminal and go to the `backend` folder:

   ```bash
   cd ~/Documents/Personal/personal-ai/backend
   source .venv/bin/activate
   uvicorn main:app --host 127.0.0.1 --port 8000
   ```

3. Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in Safari (or any browser).

## Project structure

- `README.md` — Project overview and startup instructions
- `backend/` — Python FastAPI server and its local virtual environment
  - `backend/main.py` — API server (`/`, `/health`, `/chat`) that serves the web page and forwards chat requests to Ollama
  - `backend/static/` — Plain HTML, CSS, and JavaScript files served by the backend
    - `backend/static/index.html` — The browser chat interface
  - `backend/.venv/` — Local Python virtual environment with FastAPI, uvicorn, and httpx
# personal-ai
# personal-ai
# personal-ai

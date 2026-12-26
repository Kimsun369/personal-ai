from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import httpx

# Where Ollama is listening on your Mac, and which model to use
OLLAMA_URL = "http://localhost:11434"
MODEL = "llama3.1:8b"

# Folder holding the browser chat page
STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(title="Personal AI")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
async def index():
    # Serve the chat page when opening the app in a browser
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
async def health():
    # A simple check that the server is alive
    return {"status": "ok"}


@app.post("/chat")
async def chat(request: ChatRequest):
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": request.message}],
        "stream": False,
    }
    try:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(f"{OLLAMA_URL}/api/chat", json=payload)
            response.raise_for_status()
    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail="Cannot reach Ollama. Make sure the Ollama app is running.",
        )

    data = response.json()
    return {"reply": data["message"]["content"]}
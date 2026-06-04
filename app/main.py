from fastapi import FastAPI, Header, HTTPException
from typing import Optional
from app.config import settings
from app.models import ChatRequest, PacoResponse
from app.paco_engine import process_user_message

app = FastAPI(
    title="Paco AI Agent Backend",
    description="Backend V0.3B Cloud de Paco conectado a OpenAI/ChatGPT",
    version="0.3B",
)


def check_token(x_paco_token: Optional[str]) -> None:
    if not settings.PACO_BACKEND_TOKEN:
        return
    if x_paco_token != settings.PACO_BACKEND_TOKEN:
        raise HTTPException(status_code=401, detail="Token Paco no válido")


@app.get("/")
def root():
    return {
        "service": "Paco AI Agent Backend",
        "version": "0.3B",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "Paco AI Agent Backend",
        "version": "0.3B",
    }


@app.get("/openai/status")
def openai_status(x_paco_token: Optional[str] = Header(default=None)):
    check_token(x_paco_token)
    return {
        "use_openai": settings.PACO_USE_OPENAI,
        "has_api_key": bool(settings.OPENAI_API_KEY),
        "model": settings.OPENAI_MODEL,
    }


@app.post("/paco/chat", response_model=PacoResponse)
async def paco_chat(request: ChatRequest, x_paco_token: Optional[str] = Header(default=None)):
    check_token(x_paco_token)
    return await process_user_message(request)

import logging
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from graph import compiled_graph
from state import AgentState
from config import config

logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL, logging.INFO),
    format="%(asctime)s | %(levelname)-8s | %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Customer Support AI Agent", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)

class ChatResponse(BaseModel):
    response: str
    tool_used: str | None = None

@app.get("/health")
def health():
    return {"status": "ok", "model": config.LLM_MODEL}

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    logger.info("[API] message: %s", req.message)
    initial: AgentState = {
        "user_input":   req.message,
        "messages":     [],
        "intent":       "",
        "tool_calls":   [],
        "tool_results": {},
        "response":     "",
        "error":        None,
    }
    try:
        result: AgentState = compiled_graph.invoke(initial)
    except Exception as exc:
        logger.error("[API] Error: %s", exc)
        raise HTTPException(status_code=500, detail=str(exc))

    calls     = result.get("tool_calls", [])
    tool_used = calls[0]["name"] if calls else None
    return ChatResponse(response=result.get("response") or "Sorry, I couldn't help.", tool_used=tool_used)

if __name__ == "__main__":
    uvicorn.run("app:app", host=config.APP_HOST, port=config.APP_PORT, reload=False)

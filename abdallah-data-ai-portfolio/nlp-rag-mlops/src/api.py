"""FastAPI surface for the local RAG demo."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .rag_pipeline import answer

app = FastAPI(title="NLP RAG MLOps API", version="1.0.0")


class QueryRequest(BaseModel):
    question: str = Field(min_length=1, description="Question asked against the local corpus")
    top_k: int = Field(default=3, ge=1, le=20)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "rag-api"}


@app.post("/query")
def query(payload: QueryRequest):
    try:
        return answer(payload.question, payload.top_k)
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

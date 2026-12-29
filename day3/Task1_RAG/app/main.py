
from fastapi import FastAPI
from pydantic import BaseModel
from answer import generate_answer

app = FastAPI(
    title="Week 8 Day 3 - RAG API",
    description="Customer Support Knowledge Assistant",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Customer Support RAG API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "rag-api"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):
    result = generate_answer(request.question)

    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }

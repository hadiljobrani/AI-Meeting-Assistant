from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.rag import answer

router = APIRouter(prefix="/ask", tags=["Assistant"])


class Question(BaseModel):
    question: str


@router.post("")
def ask(body: Question):
    if not body.question.strip():
        raise HTTPException(400, "Question vide")
    try:
        return answer(body.question)
    except ConnectionError:
        raise HTTPException(503, "Ollama ne repond pas : lance l'application Ollama")
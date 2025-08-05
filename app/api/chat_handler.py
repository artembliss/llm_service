from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.db import get_db
from app.repositories import chat_repository
from app.gemini_client import GeminiClient

router = APIRouter()
gemini_client = GeminiClient()


class ChatRequest(BaseModel):
    user_id: int
    message: str
    system_promt: Optional[str]  = None 

class ChatResponse(BaseModel):
    answer: str


@router.post("/chat")
def chat_endpoint(data: ChatRequest, db: Session = Depends(get_db)):
    chat_repository.save_message(db, data.user_id, "user", data.message)

    last_messages = chat_repository.get_last_messages(db, data.user_id, limit=10)
    last_messages = list(reversed(last_messages))

    history = [{"role": msg.role, "content": msg.content} for msg in last_messages]

    try:
        answer = gemini_client.send_message(
            user_message=data.message,
            history=history,
            system_prompt=data.system_promt
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    chat_repository.save_message(db, data.user_id, "model", answer)

    return ChatResponse(answer=answer)

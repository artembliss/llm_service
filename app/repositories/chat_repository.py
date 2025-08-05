from sqlalchemy.orm import Session
from app.models.db_models import ChatMessage
from datetime import datetime

def save_message(db: Session, user_id: int, role: str, content: str):
    message = ChatMessage(
        user_id=user_id,
        role=role,
        content=content,
        created_at=datetime.utcnow()
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message

def get_last_messages(db: Session, user_id: int, limit: int = 10):
    return (
        db.query(ChatMessage)
        .filter(ChatMessage.user_id == user_id)
        .order_by(ChatMessage.created_at.desc())
        .limit(limit)
        .all()
    )

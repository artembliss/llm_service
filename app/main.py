# uvicorn main:app --port 8001 --reload
from fastapi import FastAPI
from app.db import Base, engine
from app.models import db_models  
from app.api import chat_handler

print("DEBUG: Создаю таблицы...")
Base.metadata.create_all(bind=engine)
print("DEBUG: Таблицы созданы.")

app = FastAPI(title="LLM Service")

app.include_router(chat_handler.router)

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from db import SessionLocal, engine
from models import Base, Chat
from schemas import ChatCreate, ChatRead, ChatUpdate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Chat Manager API")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/chats", response_model=list[ChatRead])
def get_chats(db: Session = Depends(get_db)):
    return db.query(Chat).all()


@app.get("/chats/{chat_id}", response_model=ChatRead)
def get_chat(chat_id: int, db: Session = Depends(get_db)):
    chat = db.query(Chat).filter(Chat.id == chat_id).first()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    return chat


@app.post("/chats", response_model=ChatRead, status_code=201)
def create_chat(payload: ChatCreate, db: Session = Depends(get_db)):
    chat = Chat(**payload.model_dump())
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return chat


@app.put("/chats/{chat_id}", response_model=ChatRead)
def update_chat(chat_id: int, payload: ChatUpdate, db: Session = Depends(get_db)):
    chat = db.query(Chat).filter(Chat.id == chat_id).first()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(chat, key, value)

    db.commit()
    db.refresh(chat)
    return chat


@app.delete("/chats/{chat_id}")
def delete_chat(chat_id: int, db: Session = Depends(get_db)):
    chat = db.query(Chat).filter(Chat.id == chat_id).first()
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")

    db.delete(chat)
    db.commit()
    return {"detail": f"Chat {chat_id} deleted"}

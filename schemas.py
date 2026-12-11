from pydantic import BaseModel, ConfigDict


class ChatCreate(BaseModel):
    tg_chat_id: int
    title: str
    max_warns: int = 3
    welcome: str | None = None
    owner_id: int


class ChatUpdate(BaseModel):
    title: str | None = None
    max_warns: int | None = None
    welcome: str | None = None


class ChatRead(BaseModel):
    id: int
    tg_chat_id: int
    title: str
    max_warns: int
    welcome: str | None = None
    owner_id: int

    model_config = ConfigDict(from_attributes=True)

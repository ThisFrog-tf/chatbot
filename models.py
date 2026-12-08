from sqlalchemy import BigInteger, Boolean, Column, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship
from db import Base

chat_roles = Table(
    "chat_roles",
    Base.metadata,
    Column("chat_id", Integer, ForeignKey("chats.id"), primary_key=True),
    Column("role_id", Integer, ForeignKey("roles.id"), primary_key=True),
)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)

    chats = relationship("Chat", back_populates="owner")


class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True)
    tg_chat_id = Column(BigInteger, nullable=False)
    title = Column(String, nullable=False)
    max_warns = Column(Integer, default=3)
    welcome = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    owner = relationship("User", back_populates="chats")
    punishments = relationship("Punishment", back_populates="chat")
    rules = relationship("Rule", back_populates="chat")
    roles = relationship("Role", secondary=chat_roles, back_populates="chats")


class Punishment(Base):
    __tablename__ = "punishments"

    id = Column(Integer, primary_key=True)
    target_tg = Column(BigInteger, nullable=False)
    type = Column(String, nullable=False)  # warn, mute, ban
    reason = Column(String)
    active = Column(Boolean, default=True)
    chat_id = Column(Integer, ForeignKey("chats.id"), nullable=False)

    chat = relationship("Chat", back_populates="punishments")


class Rule(Base):
    __tablename__ = "rules"

    id = Column(Integer, primary_key=True)
    keyword = Column(String, nullable=False)
    action = Column(String, nullable=False)  # delete, warn, mute
    chat_id = Column(Integer, ForeignKey("chats.id"), nullable=False)

    chat = relationship("Chat", back_populates="rules")


class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    level = Column(Integer, nullable=False)

    chats = relationship("Chat", secondary=chat_roles, back_populates="roles")

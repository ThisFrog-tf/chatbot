from db import SessionLocal, engine
from models import Base, Chat, Punishment, Role, Rule, User

Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    if db.query(User).count() == 0:
        admin1 = User(name="Alex", email="alex@example.com")
        admin2 = User(name="Dana", email="dana@example.com")
        db.add_all([admin1, admin2])
        db.flush()

        role_mod = Role(name="Moderator", level=2)
        role_admin = Role(name="Admin", level=3)
        db.add_all([role_mod, role_admin])
        db.flush()

        chat1 = Chat(
            tg_chat_id=-1001234567890,
            title="Squad HQ",
            max_warns=3,
            welcome="Добро пожаловать, читай правила.",
            owner_id=admin1.id,
        )
        chat2 = Chat(
            tg_chat_id=-1009876543210,
            title="Dev Chat",
            max_warns=5,
            welcome="Привет в чате.",
            owner_id=admin2.id,
        )
        chat1.roles.extend([role_mod, role_admin])
        chat2.roles.append(role_mod)
        db.add_all([chat1, chat2])
        db.flush()

        punishments = [
            Punishment(target_tg=555111222, type="warn", reason="флуд", active=True, chat_id=chat1.id),
            Punishment(target_tg=555111333, type="mute", reason="спам ссылками", active=True, chat_id=chat1.id),
            Punishment(target_tg=555111444, type="ban", reason="оскорбления", active=True, chat_id=chat1.id),
            Punishment(target_tg=555111555, type="warn", reason="капс", active=False, chat_id=chat2.id),
        ]
        rules = [
            Rule(keyword="http://", action="delete", chat_id=chat1.id),
            Rule(keyword="казино", action="ban", chat_id=chat1.id),
            Rule(keyword="реклама", action="mute", chat_id=chat2.id),
        ]
        db.add_all(punishments + rules)

        db.commit()
        print("База заполнена тестовыми данными.")
    else:
        print("Данные уже есть.")
finally:
    db.close()

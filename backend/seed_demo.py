"""Create local demo accounts. Change these passwords before any shared deployment."""
from sqlalchemy import select
from app.db import Base, engine, SessionLocal
from app.models import User
from app.security import hash_password

DEMO_USERS = [
    ("scriptwriter@cineverse.local", "Scriptwriter Demo", "scriptwriter", "WriteFilm!2026"),
    ("director@cineverse.local", "Director Demo", "director", "DirectFilm!2026"),
    ("producer@cineverse.local", "Producer Demo", "producer", "ProduceFilm!2026"),
    ("admin@cineverse.local", "CineVerse Admin", "admin", "AdminFilm!2026"),
]
Base.metadata.create_all(bind=engine)
db = SessionLocal()
try:
    for email, name, role, password in DEMO_USERS:
        if not db.scalar(select(User).where(User.email == email)):
            db.add(User(email=email, name=name, role=role, password_hash=hash_password(password)))
    db.commit()
    print("Local demo accounts are ready:")
    for email, name, role, password in DEMO_USERS:
        print(f"{role:12} {email:36} {password}")
    print("These are development-only credentials. Change them before deployment.")
finally:
    db.close()

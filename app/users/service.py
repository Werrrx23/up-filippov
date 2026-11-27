from pwdlib import PasswordHash
from sqlalchemy.orm import Session
from app.users.models import User
from app.users.schemas import UserCreate

password_hasher = PasswordHash.recommended()


def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()


def create_user(db: Session, user_data: UserCreate):
    hashed_password = password_hasher.hash(user_data.password)
    new_user = User(
        username=user_data.username,
        password_hash=hashed_password,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

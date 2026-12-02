import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session

from app.auth.models import AuthSession
from app.users.models import User
from app.users.service import get_user_by_username, password_hasher

SESSION_TTL_SECONDS = 86400


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def authenticate_user(db: Session, username: str, password: str) -> User | None:
    user = get_user_by_username(db, username)
    if not user:
        return None
    if not password_hasher.verify(password, user.password_hash):
        return None
    return user


def create_auth_session(db: Session, user_id: int) -> str:
    raw_token = secrets.token_urlsafe(32)
    token_hash = hash_token(raw_token)
    expires_at = datetime.now(timezone.utc) + timedelta(seconds=SESSION_TTL_SECONDS)

    new_session = AuthSession(
        user_id=user_id,
        token_hash=token_hash,
        expires_at=expires_at,
    )
    db.add(new_session)
    db.commit()
    db.refresh(new_session)

    return raw_token

def get_active_session_by_token(db: Session, raw_token: str) -> AuthSession | None:
    token_hash = hash_token(raw_token)
    session = (
        db.query(AuthSession)
        .filter(AuthSession.token_hash == token_hash)
        .first()
    )
    if not session:
        return None

    expires_at = session.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if expires_at <= datetime.now(timezone.utc):
        db.delete(session)
        db.commit()
        return None
    return session

def revoke_session(db: Session, session: AuthSession) -> None:
    db.delete(session)
    db.commit()

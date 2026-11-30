from fastapi import Depends, HTTPException, Request, status
from fastapi.security import APIKeyCookie, HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.auth import service
from app.auth.models import AuthSession
from app.core.database import get_db
from app.users.models import User

bearer_scheme = HTTPBearer(auto_error=False)
cookie_scheme = APIKeyCookie(name="access_token", auto_error=False)


def _unauthorized(detail: str) -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_current_session(
    request: Request,
    bearer: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    cookie_token: str | None = Depends(cookie_scheme),
    db: Session = Depends(get_db),
) -> AuthSession:
    auth_header = request.headers.get("Authorization")

    if auth_header is not None:
        if not bearer or not bearer.credentials:
            raise _unauthorized("Некорректный заголовок авторизации")
        raw_token = bearer.credentials
    elif cookie_token:
        raw_token = cookie_token
    else:
        raise _unauthorized("Не передан токен авторизации")

    session = service.get_active_session_by_token(db, raw_token)
    if not session:
        raise _unauthorized("Недействительный или истёкший токен")

    return session


def get_current_user(
    session: AuthSession = Depends(get_current_session),
) -> User:
    return session.user

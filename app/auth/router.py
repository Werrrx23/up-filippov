from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.auth import service
from app.auth.dependencies import get_current_session
from app.auth.models import AuthSession
from app.auth.schemas import LoginRequest, TokenResponse
from app.database import get_db

router = APIRouter(prefix="/api/auth", tags=["Auth"])

COOKIE_NAME = "access_token"


@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(
    login_data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db),
):
    user = service.authenticate_user(db, login_data.username, login_data.password)
    if not user:
       user = service.authenticate_user(db, login_data.username, login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = service.create_auth_session(db, user.id)

    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        httponly=True,
        samesite="lax",
        path="/",
        max_age=service.SESSION_TTL_SECONDS,
    )

    return TokenResponse(
        access_token=token,
        token_type="bearer",
        expires_in=service.SESSION_TTL_SECONDS,
    )


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(
    response: Response,
    current_session: AuthSession = Depends(get_current_session),
    db: Session = Depends(get_db),
):
    service.revoke_session(db, current_session)
    response.delete_cookie(key=COOKIE_NAME, path="/")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

"""Authentication endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Response, status

from app.api.deps import AppSettings, require_session
from app.schemas.auth import AuthStatus, LoginRequest
from app.services.auth_service import SESSION_COOKIE_NAME, AuthService
from app.utils.errors import UnauthorizedError

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=AuthStatus)
def login(payload: LoginRequest, response: Response, settings: AppSettings) -> AuthStatus:
    """Verify the shared password and issue a session cookie."""
    auth_service = AuthService(settings)
    if not auth_service.verify_password(payload.password):
        raise UnauthorizedError("Incorrect password.")

    token = auth_service.create_session_token()
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=token,
        max_age=settings.session_max_age_days * 86400,
        httponly=True,
        samesite="lax",
        secure=False,
        path="/",
    )
    return AuthStatus(authenticated=True)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
def logout(response: Response) -> None:
    """Clear the session cookie."""
    response.delete_cookie(key=SESSION_COOKIE_NAME, path="/")


@router.get("/me", response_model=AuthStatus, dependencies=[Depends(require_session)])
def read_me() -> AuthStatus:
    """Confirm whether the current session is authenticated."""
    return AuthStatus(authenticated=True)
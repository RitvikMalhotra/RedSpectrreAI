"""Shared FastAPI dependencies.

Declaring dependencies in one module keeps route signatures short and gives tests
a single place to override.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import Cookie, Depends
from sqlalchemy.orm import Session, sessionmaker

from app.config.settings import Settings, get_settings
from app.database.session import get_db, get_session_factory
from app.services.auth_service import SESSION_COOKIE_NAME, AuthService
from app.utils.errors import UnauthorizedError

DbSession = Annotated[Session, Depends(get_db)]
AppSettings = Annotated[Settings, Depends(get_settings)]
SessionFactory = Annotated[sessionmaker[Session], Depends(get_session_factory)]


def require_session(
    settings: AppSettings,
    session_token: Annotated[str | None, Cookie(alias=SESSION_COOKIE_NAME)] = None,
) -> None:
    """Require a valid session cookie on protected routes; raise 401 otherwise."""
    if not session_token or not AuthService(settings).verify_session_token(session_token):
        raise UnauthorizedError("Authentication required.")
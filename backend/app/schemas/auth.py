"""Auth request/response schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    """Login request body."""

    password: str = Field(min_length=1, max_length=200)


class AuthStatus(BaseModel):
    """Current authentication status."""

    authenticated: bool
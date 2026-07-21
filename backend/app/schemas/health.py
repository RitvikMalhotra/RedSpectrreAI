"""Schemas for the health endpoint."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

DatabaseStatus = Literal["connected", "unreachable"]


class HealthResponse(BaseModel):
    """Service health snapshot returned to the frontend."""

    status: Literal["ok", "degraded"] = Field(description="Overall service status")
    app_name: str
    version: str
    environment: str
    database: DatabaseStatus
    database_dialect: str
    ai_provider: str
    timestamp: datetime
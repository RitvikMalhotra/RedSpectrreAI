"""Target request/response schemas."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.target import TargetType


class TargetBase(BaseModel):
    """Fields shared by create and read schemas."""

    type: TargetType
    value: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=500)
    tags: list[str] = Field(default_factory=list)
    notes: str | None = None


class TargetCreate(TargetBase):
    """Payload to create a target."""


class TargetUpdate(BaseModel):
    """Payload to partially update a target. All fields optional."""

    type: TargetType | None = None
    value: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=500)
    tags: list[str] | None = None
    notes: str | None = None


class TargetRead(TargetBase):
    """Target as returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    assessment_id: str
    created_at: datetime
    updated_at: datetime
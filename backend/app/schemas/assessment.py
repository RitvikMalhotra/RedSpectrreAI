"""Assessment request/response schemas."""

from __future__ import annotations

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.assessment import AssessmentStatus


class AssessmentBase(BaseModel):
    """Fields shared by create and read schemas."""

    name: str = Field(min_length=1, max_length=200)
    client_name: str | None = Field(default=None, max_length=200)
    status: AssessmentStatus = AssessmentStatus.PLANNING
    is_authorized: bool = False
    authorized_by: str | None = Field(default=None, max_length=200)
    authorization_reference: str | None = Field(default=None, max_length=200)
    scope_notes: str | None = None
    scope_start_date: date | None = None
    scope_end_date: date | None = None
    notes: str | None = None


class AssessmentCreate(AssessmentBase):
    """Payload to create an assessment."""


class AssessmentUpdate(BaseModel):
    """Payload to partially update an assessment. All fields optional."""

    name: str | None = Field(default=None, min_length=1, max_length=200)
    client_name: str | None = Field(default=None, max_length=200)
    status: AssessmentStatus | None = None
    is_authorized: bool | None = None
    authorized_by: str | None = Field(default=None, max_length=200)
    authorization_reference: str | None = Field(default=None, max_length=200)
    scope_notes: str | None = None
    scope_start_date: date | None = None
    scope_end_date: date | None = None
    notes: str | None = None


class AssessmentRead(AssessmentBase):
    """Assessment as returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    created_at: datetime
    updated_at: datetime
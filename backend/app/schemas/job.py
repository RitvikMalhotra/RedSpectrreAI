"""Job (recon scan) response schema."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.job import JobStatus


class JobRead(BaseModel):
    """A recon job as returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    target_id: str
    job_type: str
    status: JobStatus
    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime
    updated_at: datetime
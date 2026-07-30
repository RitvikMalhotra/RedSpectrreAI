"""Finding response schema."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict

from app.models.finding import FindingCategory


class FindingRead(BaseModel):
    """A recon finding as returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    target_id: str
    job_id: str
    category: FindingCategory
    title: str
    detail: str | None
    raw_data: Any
    created_at: datetime
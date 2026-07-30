"""Finding model.

A finding is one discrete, structured observation produced by a job - one DNS
record, one HTTP header snapshot, one TLS certificate summary. Keeping findings
granular (rather than one blob per job) is what lets Milestone 4's AI layer and
Milestone 6's report generator reason over individual, typed observations.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Any

from sqlalchemy import JSON, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class FindingCategory(StrEnum):
    """What kind of observation a finding represents."""

    DNS = "dns"
    HTTP_HEADERS = "http_headers"
    TLS_CERTIFICATE = "tls_certificate"


class Finding(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A single structured observation produced by a recon job."""

    __tablename__ = "findings"

    target_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("targets.id", ondelete="CASCADE"), nullable=False, index=True
    )
    job_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False, index=True
    )
    category: Mapped[str] = mapped_column(String(32), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    detail: Mapped[str | None] = mapped_column(Text, nullable=True)
    raw_data: Mapped[Any | None] = mapped_column(JSON, nullable=True)
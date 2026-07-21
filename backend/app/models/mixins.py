"""Reusable model mixins.

Primary keys are UUID strings rather than autoincrementing integers: assessment
and finding identifiers appear in exported reports and URLs, and sequential IDs
leak record counts. Storing them as 36-character strings keeps SQLite and
PostgreSQL behaviour identical.
"""

from __future__ import annotations

import uuid
from datetime import UTC, datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column


def new_uuid() -> str:
    """Generate a new string UUID for use as a primary key."""
    return str(uuid.uuid4())


def utc_now() -> datetime:
    """Return the current time as a timezone-aware UTC datetime."""
    return datetime.now(UTC)


class UUIDPrimaryKeyMixin:
    """Adds a string UUID primary key named ``id``."""

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=new_uuid,
    )


class TimestampMixin:
    """Adds ``created_at`` and ``updated_at`` columns maintained by the ORM."""

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
        onupdate=utc_now,
        server_default=func.now(),
    )
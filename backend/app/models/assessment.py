"""Assessment model.

An assessment represents one authorised security engagement. The authorisation
fields exist so target creation can be gated on explicit, recorded authorisation
rather than relying on a disclaimer alone - see TargetService.create.
"""

from __future__ import annotations

from datetime import date
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Date, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.target import Target


class AssessmentStatus(StrEnum):
    """Lifecycle status of an assessment."""

    PLANNING = "planning"
    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class Assessment(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A single security assessment engagement."""

    __tablename__ = "assessments"

    name: Mapped[str] = mapped_column(String(200), nullable=False)
    client_name: Mapped[str | None] = mapped_column(String(200), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="planning")

    is_authorized: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    authorized_by: Mapped[str | None] = mapped_column(String(200), nullable=True)
    authorization_reference: Mapped[str | None] = mapped_column(String(200), nullable=True)
    scope_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    scope_start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    scope_end_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    targets: Mapped[list[Target]] = relationship(
        back_populates="assessment", cascade="all, delete-orphan"
    )
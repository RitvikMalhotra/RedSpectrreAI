"""Target model.

A target belongs to exactly one assessment. Creating a target is blocked unless
the parent assessment is explicitly marked authorised - see TargetService.create.
"""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import JSON, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.assessment import Assessment


class TargetType(StrEnum):
    """Supported target identifier types."""

    IP_ADDRESS = "ip_address"
    DOMAIN = "domain"
    HOSTNAME = "hostname"
    CIDR = "cidr"


class Target(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A single in-scope target within an assessment."""

    __tablename__ = "targets"

    assessment_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("assessments.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    type: Mapped[str] = mapped_column(String(32), nullable=False)
    value: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(String(500), nullable=True)
    tags: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    assessment: Mapped[Assessment] = relationship(back_populates="targets")
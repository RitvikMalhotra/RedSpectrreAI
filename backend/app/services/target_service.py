"""Target business logic.

Target creation is gated on the parent assessment being explicitly marked
authorised. This is the enforcement point for "authorised assessments only" -
a checked precondition, not just a comment.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.assessment import Assessment
from app.models.target import Target
from app.schemas.target import TargetCreate, TargetUpdate
from app.utils.errors import NotFoundError, ScopeNotAuthorizedError


class TargetService:
    """CRUD operations for targets, scoped to a parent assessment."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def _get_assessment(self, assessment_id: str) -> Assessment:
        assessment = self._session.get(Assessment, assessment_id)
        if assessment is None:
            raise NotFoundError(f"Assessment '{assessment_id}' not found.")
        return assessment

    def list(self, assessment_id: str) -> list[Target]:
        self._get_assessment(assessment_id)
        stmt = (
            select(Target)
            .where(Target.assessment_id == assessment_id)
            .order_by(Target.created_at.desc())
        )
        return list(self._session.execute(stmt).scalars())

    def get(self, assessment_id: str, target_id: str) -> Target:
        target = self._session.get(Target, target_id)
        if target is None or target.assessment_id != assessment_id:
            raise NotFoundError(f"Target '{target_id}' not found.")
        return target

    def create(self, assessment_id: str, data: TargetCreate) -> Target:
        assessment = self._get_assessment(assessment_id)
        if not assessment.is_authorized:
            raise ScopeNotAuthorizedError(
                "This assessment is not marked as authorised. Record explicit "
                "written authorisation on the assessment before adding targets."
            )
        target = Target(
            assessment_id=assessment_id,
            type=data.type,
            value=data.value,
            description=data.description,
            tags=data.tags,
            notes=data.notes,
        )
        self._session.add(target)
        self._session.flush()
        self._session.refresh(target)
        return target

    def update(self, assessment_id: str, target_id: str, data: TargetUpdate) -> Target:
        target = self.get(assessment_id, target_id)
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(target, field, value)
        self._session.flush()
        self._session.refresh(target)
        return target

    def delete(self, assessment_id: str, target_id: str) -> None:
        target = self.get(assessment_id, target_id)
        self._session.delete(target)
        self._session.flush()
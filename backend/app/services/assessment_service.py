"""Assessment business logic."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.assessment import Assessment
from app.schemas.assessment import AssessmentCreate, AssessmentUpdate
from app.utils.errors import NotFoundError


class AssessmentService:
    """CRUD operations for assessments."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def list(self) -> list[Assessment]:
        stmt = select(Assessment).order_by(Assessment.created_at.desc())
        return list(self._session.execute(stmt).scalars())

    def get(self, assessment_id: str) -> Assessment:
        assessment = self._session.get(Assessment, assessment_id)
        if assessment is None:
            raise NotFoundError(f"Assessment '{assessment_id}' not found.")
        return assessment

    def create(self, data: AssessmentCreate) -> Assessment:
        assessment = Assessment(
            name=data.name,
            client_name=data.client_name,
            status=data.status,
            is_authorized=data.is_authorized,
            authorized_by=data.authorized_by,
            authorization_reference=data.authorization_reference,
            scope_notes=data.scope_notes,
            scope_start_date=data.scope_start_date,
            scope_end_date=data.scope_end_date,
            notes=data.notes,
        )
        self._session.add(assessment)
        self._session.flush()
        self._session.refresh(assessment)
        return assessment

    def update(self, assessment_id: str, data: AssessmentUpdate) -> Assessment:
        assessment = self.get(assessment_id)
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(assessment, field, value)
        self._session.flush()
        self._session.refresh(assessment)
        return assessment

    def delete(self, assessment_id: str) -> None:
        assessment = self.get(assessment_id)
        self._session.delete(assessment)
        self._session.flush()
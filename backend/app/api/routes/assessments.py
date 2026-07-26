"""Assessment endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, status

from app.api.deps import DbSession, require_session
from app.models.assessment import Assessment
from app.schemas.assessment import AssessmentCreate, AssessmentRead, AssessmentUpdate
from app.services.assessment_service import AssessmentService

router = APIRouter(
    prefix="/assessments", tags=["Assessments"], dependencies=[Depends(require_session)]
)


@router.get("", response_model=list[AssessmentRead])
def list_assessments(session: DbSession) -> list[Assessment]:
    return AssessmentService(session).list()


@router.post("", response_model=AssessmentRead, status_code=status.HTTP_201_CREATED)
def create_assessment(payload: AssessmentCreate, session: DbSession) -> Assessment:
    return AssessmentService(session).create(payload)


@router.get("/{assessment_id}", response_model=AssessmentRead)
def get_assessment(assessment_id: str, session: DbSession) -> Assessment:
    return AssessmentService(session).get(assessment_id)


@router.patch("/{assessment_id}", response_model=AssessmentRead)
def update_assessment(
    assessment_id: str, payload: AssessmentUpdate, session: DbSession
) -> Assessment:
    return AssessmentService(session).update(assessment_id, payload)


@router.delete(
    "/{assessment_id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None
)
def delete_assessment(assessment_id: str, session: DbSession) -> None:
    AssessmentService(session).delete(assessment_id)
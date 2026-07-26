"""Target endpoints, nested under a parent assessment."""

from __future__ import annotations

from fastapi import APIRouter, Depends, status

from app.api.deps import DbSession, require_session
from app.models.target import Target
from app.schemas.target import TargetCreate, TargetRead, TargetUpdate
from app.services.target_service import TargetService

router = APIRouter(
    prefix="/assessments/{assessment_id}/targets",
    tags=["Targets"],
    dependencies=[Depends(require_session)],
)


@router.get("", response_model=list[TargetRead])
def list_targets(assessment_id: str, session: DbSession) -> list[Target]:
    return TargetService(session).list(assessment_id)


@router.post("", response_model=TargetRead, status_code=status.HTTP_201_CREATED)
def create_target(assessment_id: str, payload: TargetCreate, session: DbSession) -> Target:
    return TargetService(session).create(assessment_id, payload)


@router.get("/{target_id}", response_model=TargetRead)
def get_target(assessment_id: str, target_id: str, session: DbSession) -> Target:
    return TargetService(session).get(assessment_id, target_id)


@router.patch("/{target_id}", response_model=TargetRead)
def update_target(
    assessment_id: str, target_id: str, payload: TargetUpdate, session: DbSession
) -> Target:
    return TargetService(session).update(assessment_id, target_id, payload)


@router.delete(
    "/{target_id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None
)
def delete_target(assessment_id: str, target_id: str, session: DbSession) -> None:
    TargetService(session).delete(assessment_id, target_id)
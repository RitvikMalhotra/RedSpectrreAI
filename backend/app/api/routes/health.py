"""Health and readiness endpoints."""

from __future__ import annotations

from fastapi import APIRouter, status

from app.api.deps import AppSettings, DbSession
from app.schemas.health import HealthResponse
from app.services.health_service import HealthService

router = APIRouter(prefix="/health", tags=["System"])


@router.get(
    "",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Service health",
    description="Reports application metadata and whether the database is reachable.",
)
def read_health(session: DbSession, settings: AppSettings) -> HealthResponse:
    """Return a health snapshot for the frontend status indicator."""
    return HealthService(session, settings).check()
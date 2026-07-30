"""Recon scan (job) and finding endpoints, nested under a target."""

from __future__ import annotations

from fastapi import APIRouter, BackgroundTasks, Depends, status

from app.api.deps import DbSession, SessionFactory, require_session
from app.models.finding import Finding
from app.models.job import Job
from app.schemas.finding import FindingRead
from app.schemas.job import JobRead
from app.services.job_service import JobService
from app.services.recon_runner import run_recon_job

router = APIRouter(
    prefix="/assessments/{assessment_id}/targets/{target_id}",
    tags=["Reconnaissance"],
    dependencies=[Depends(require_session)],
)


@router.post("/scans", response_model=JobRead, status_code=status.HTTP_202_ACCEPTED)
def start_scan(
    assessment_id: str,
    target_id: str,
    background_tasks: BackgroundTasks,
    session: DbSession,
    session_factory: SessionFactory,
) -> Job:
    job = JobService(session).create_pending_job(assessment_id, target_id)
    background_tasks.add_task(run_recon_job, job.id, session_factory)
    return job


@router.get("/scans", response_model=list[JobRead])
def list_scans(assessment_id: str, target_id: str, session: DbSession) -> list[Job]:
    return JobService(session).list_for_target(assessment_id, target_id)


@router.get("/scans/{job_id}", response_model=JobRead)
def get_scan(assessment_id: str, target_id: str, job_id: str, session: DbSession) -> Job:
    return JobService(session).get(assessment_id, target_id, job_id)


@router.get("/findings", response_model=list[FindingRead])
def list_findings(assessment_id: str, target_id: str, session: DbSession) -> list[Finding]:
    return JobService(session).list_findings(assessment_id, target_id)
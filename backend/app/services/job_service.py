"""Job business logic: creating recon jobs and reading job/finding state.

Scheduling the actual background execution is the HTTP layer's responsibility
(via FastAPI's BackgroundTasks) - this service only creates the job record and
enforces scope authorisation, keeping it free of any web-framework dependency.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.assessment import Assessment
from app.models.finding import Finding
from app.models.job import Job, JobStatus
from app.models.target import Target
from app.utils.errors import NotFoundError, ScopeNotAuthorizedError


class JobService:
    """Creates recon jobs and reads job/finding state, scoped to a target."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def _get_target(self, assessment_id: str, target_id: str) -> Target:
        target = self._session.get(Target, target_id)
        if target is None or target.assessment_id != assessment_id:
            raise NotFoundError(f"Target '{target_id}' not found.")
        return target

    def create_pending_job(self, assessment_id: str, target_id: str) -> Job:
        target = self._get_target(assessment_id, target_id)
        assessment = self._session.get(Assessment, assessment_id)
        if assessment is None or not assessment.is_authorized:
            raise ScopeNotAuthorizedError(
                "This assessment is not marked as authorised. Scans cannot run "
                "against unauthorised targets."
            )

        job = Job(target_id=target.id, job_type="recon_basic", status=JobStatus.PENDING)
        self._session.add(job)
        self._session.flush()
        self._session.refresh(job)
        return job

    def list_for_target(self, assessment_id: str, target_id: str) -> list[Job]:
        self._get_target(assessment_id, target_id)
        stmt = select(Job).where(Job.target_id == target_id).order_by(Job.created_at.desc())
        return list(self._session.execute(stmt).scalars())

    def get(self, assessment_id: str, target_id: str, job_id: str) -> Job:
        self._get_target(assessment_id, target_id)
        job = self._session.get(Job, job_id)
        if job is None or job.target_id != target_id:
            raise NotFoundError(f"Job '{job_id}' not found.")
        return job

    def list_findings(self, assessment_id: str, target_id: str) -> list[Finding]:
        self._get_target(assessment_id, target_id)
        stmt = (
            select(Finding)
            .where(Finding.target_id == target_id)
            .order_by(Finding.created_at.desc())
        )
        return list(self._session.execute(stmt).scalars())
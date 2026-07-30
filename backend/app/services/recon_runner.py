"""Background execution entrypoint for recon jobs.

Runs outside the request/response cycle via FastAPI's BackgroundTasks, so it opens
its own database session rather than reusing the request-scoped one, which is
already closed by the time a background task runs. The session factory is passed
in explicitly - rather than imported as a module-level singleton - so tests can
substitute their own isolated database instead of silently hitting the real one.
"""

from __future__ import annotations

from sqlalchemy.orm import Session, sessionmaker

from app.config.logging import get_logger
from app.models.finding import Finding
from app.models.job import Job, JobStatus
from app.models.mixins import utc_now
from app.models.target import Target
from app.services.recon_service import ReconService

logger = get_logger(__name__)


def run_recon_job(job_id: str, session_factory: sessionmaker[Session]) -> None:
    """Execute a recon job by id and persist its findings and final status."""
    session = session_factory()
    try:
        job = session.get(Job, job_id)
        if job is None:
            logger.warning("Recon job %s not found; nothing to run.", job_id)
            return

        job.status = JobStatus.RUNNING
        job.started_at = utc_now()
        session.flush()

        target = session.get(Target, job.target_id)
        if target is None:
            job.status = JobStatus.FAILED
            job.error_message = "Target no longer exists."
            job.completed_at = utc_now()
            session.commit()
            return

        try:
            findings = ReconService().run(target.type, target.value)
        except Exception as exc:
            job.status = JobStatus.FAILED
            job.error_message = str(exc)[:500]
        else:
            for payload in findings:
                session.add(
                    Finding(
                        target_id=target.id,
                        job_id=job.id,
                        category=payload["category"],
                        title=payload["title"],
                        detail=payload["detail"],
                        raw_data=payload["raw_data"],
                    )
                )
            job.status = JobStatus.COMPLETED

        job.completed_at = utc_now()
        session.commit()
    except Exception:
        logger.exception("Unexpected error running recon job %s", job_id)
        session.rollback()
    finally:
        session.close()
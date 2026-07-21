"""Health check logic."""

from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app import __version__
from app.config.logging import get_logger
from app.config.settings import Settings
from app.models.mixins import utc_now
from app.schemas.health import HealthResponse

logger = get_logger(__name__)


class HealthService:
    """Reports whether the application and its dependencies are usable."""

    def __init__(self, session: Session, settings: Settings) -> None:
        self._session = session
        self._settings = settings

    def check(self) -> HealthResponse:
        """Build a health snapshot, probing the database connection."""
        database_ok = self._probe_database()
        return HealthResponse(
            status="ok" if database_ok else "degraded",
            app_name=self._settings.app_name,
            version=__version__,
            environment=str(self._settings.environment),
            database="connected" if database_ok else "unreachable",
            database_dialect=self._session.bind.dialect.name if self._session.bind else "unknown",
            ai_provider=str(self._settings.ai_provider),
            timestamp=utc_now(),
        )

    def _probe_database(self) -> bool:
        """Run a trivial query to confirm the database answers."""
        try:
            self._session.execute(text("SELECT 1"))
        except SQLAlchemyError:
            logger.exception("Database health probe failed")
            return False
        return True
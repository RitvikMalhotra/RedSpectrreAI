"""Engine and session lifecycle.

The engine is created lazily and cached, which keeps import order simple and lets
tests point the application at a different database before the first connection.
"""

from __future__ import annotations

from collections.abc import Generator, Iterator
from contextlib import contextmanager
from functools import lru_cache

from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import Session, sessionmaker

from app.config.settings import Settings, get_settings


def _build_engine(settings: Settings) -> Engine:
    """Create a SQLAlchemy engine for the configured database."""
    connect_args: dict[str, object] = {}
    if settings.is_sqlite:
        # SQLite connections are bound to the creating thread by default; FastAPI
        # runs sync endpoints in a threadpool, so this must be relaxed.
        connect_args["check_same_thread"] = False

    engine = create_engine(
        settings.database_url,
        echo=settings.sql_echo,
        pool_pre_ping=True,
        future=True,
        connect_args=connect_args,
    )

    if settings.is_sqlite:
        # SQLite does not enforce foreign keys unless explicitly told to.
        @event.listens_for(engine, "connect")
        def _enable_sqlite_foreign_keys(dbapi_connection, _connection_record) -> None:  # type: ignore[no-untyped-def]
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

    return engine


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    """Return the cached process-wide engine."""
    return _build_engine(get_settings())


@lru_cache(maxsize=1)
def get_session_factory() -> sessionmaker[Session]:
    """Return the cached session factory bound to the engine."""
    return sessionmaker(bind=get_engine(), autoflush=False, expire_on_commit=False)


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency yielding a request-scoped session.

    The session is rolled back on any exception so a failed request can never leak
    partial writes into a later one.
    """
    session = get_session_factory()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


@contextmanager
def session_scope() -> Iterator[Session]:
    """Session context manager for code outside the request cycle.

    Used by background jobs, CLI scripts and scanners from later milestones.
    """
    session = get_session_factory()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
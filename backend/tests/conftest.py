"""Shared pytest fixtures.

Tests run against an isolated SQLite file database created per test session. The
application's ``get_db``, ``get_settings``, and ``get_session_factory`` dependencies
are all overridden so no test - including background job execution - can reach the
real development database or the real .env configuration.
"""

from __future__ import annotations

from collections.abc import Generator, Iterator
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

import app.models
from app.config.settings import Environment, Settings, get_settings
from app.database.base import Base
from app.database.session import get_db, get_session_factory
from app.main import create_app


@pytest.fixture(scope="session")
def settings(tmp_path_factory: pytest.TempPathFactory) -> Settings:
    """Settings pointed at a throwaway SQLite database with a known test password."""
    db_path: Path = tmp_path_factory.mktemp("db") / "test.db"
    return Settings(
        environment=Environment.TESTING,
        debug=False,
        database_url=f"sqlite:///{db_path}",
        storage_dir=tmp_path_factory.mktemp("storage"),
        app_password="test-password-123",
        session_secret="test-session-secret-key-not-for-production-use",
    )


@pytest.fixture(scope="session")
def session_factory(settings: Settings) -> Iterator[sessionmaker[Session]]:
    """Create the schema once and yield a session factory."""
    engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    yield sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture
def db_session(session_factory: sessionmaker[Session]) -> Generator[Session, None, None]:
    """Yield a session that is rolled back after each test."""
    session = session_factory()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


@pytest.fixture
def app(settings: Settings, session_factory: sessionmaker[Session]) -> FastAPI:
    """Application instance wired to the test database and test settings."""
    application = create_app(settings)

    def _override_get_db() -> Generator[Session, None, None]:
        session = session_factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    application.dependency_overrides[get_db] = _override_get_db
    application.dependency_overrides[get_settings] = lambda: settings
    application.dependency_overrides[get_session_factory] = lambda: session_factory
    return application


@pytest.fixture
def client(app: FastAPI) -> Iterator[TestClient]:
    """HTTP client bound to the test application."""
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def auth_client(client: TestClient, settings: Settings) -> TestClient:
    """A TestClient that has already logged in and holds a valid session cookie."""
    response = client.post("/api/v1/auth/login", json={"password": settings.app_password})
    assert response.status_code == 200
    return client
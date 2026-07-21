"""Tests for the health endpoint and service."""

from __future__ import annotations

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.config.settings import Settings
from app.services.health_service import HealthService


def test_health_endpoint_returns_ok(client: TestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["database"] == "connected"
    assert payload["app_name"] == "RedSpectre AI"
    assert payload["environment"] == "testing"


def test_health_service_reports_dialect(db_session: Session, settings: Settings) -> None:
    result = HealthService(db_session, settings).check()
    assert result.database_dialect == "sqlite"
    assert result.status == "ok"


def test_openapi_schema_is_generated(client: TestClient) -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/api/v1/health" in response.json()["paths"]


def test_unknown_route_returns_error_envelope(client: TestClient) -> None:
    response = client.get("/api/v1/does-not-exist")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "http_error"
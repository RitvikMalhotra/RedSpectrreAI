"""Tests for authentication endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.config.settings import Settings


def test_login_with_wrong_password_is_rejected(client: TestClient) -> None:
    response = client.post("/api/v1/auth/login", json={"password": "wrong"})
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "unauthorized"


def test_login_with_correct_password_sets_session(client: TestClient, settings: Settings) -> None:
    response = client.post("/api/v1/auth/login", json={"password": settings.app_password})
    assert response.status_code == 200
    assert response.json()["authenticated"] is True
    assert "redspectre_session" in response.cookies


def test_me_requires_authentication(client: TestClient) -> None:
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401


def test_me_succeeds_after_login(auth_client: TestClient) -> None:
    response = auth_client.get("/api/v1/auth/me")
    assert response.status_code == 200
    assert response.json()["authenticated"] is True


def test_logout_clears_session(auth_client: TestClient) -> None:
    logout_response = auth_client.post("/api/v1/auth/logout")
    assert logout_response.status_code == 204

    me_response = auth_client.get("/api/v1/auth/me")
    assert me_response.status_code == 401
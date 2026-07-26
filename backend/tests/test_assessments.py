"""Tests for assessment CRUD endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_assessments_require_authentication(client: TestClient) -> None:
    response = client.get("/api/v1/assessments")
    assert response.status_code == 401


def test_create_and_list_assessment(auth_client: TestClient) -> None:
    create_response = auth_client.post(
        "/api/v1/assessments",
        json={"name": "Acme Corp External Assessment", "client_name": "Acme Corp"},
    )
    assert create_response.status_code == 201
    body = create_response.json()
    assert body["name"] == "Acme Corp External Assessment"
    assert body["status"] == "planning"
    assert body["is_authorized"] is False

    list_response = auth_client.get("/api/v1/assessments")
    assert list_response.status_code == 200
    assert any(item["id"] == body["id"] for item in list_response.json())


def test_get_missing_assessment_returns_404(auth_client: TestClient) -> None:
    response = auth_client.get("/api/v1/assessments/does-not-exist")
    assert response.status_code == 404


def test_update_assessment_authorization(auth_client: TestClient) -> None:
    create_response = auth_client.post(
        "/api/v1/assessments", json={"name": "Internal Network Review"}
    )
    assessment_id = create_response.json()["id"]

    update_response = auth_client.patch(
        f"/api/v1/assessments/{assessment_id}",
        json={"is_authorized": True, "authorized_by": "Jane Doe, CISO"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["is_authorized"] is True
    assert update_response.json()["authorized_by"] == "Jane Doe, CISO"


def test_delete_assessment(auth_client: TestClient) -> None:
    create_response = auth_client.post("/api/v1/assessments", json={"name": "Temp Assessment"})
    assessment_id = create_response.json()["id"]

    delete_response = auth_client.delete(f"/api/v1/assessments/{assessment_id}")
    assert delete_response.status_code == 204

    get_response = auth_client.get(f"/api/v1/assessments/{assessment_id}")
    assert get_response.status_code == 404
"""Tests for target CRUD endpoints and scope authorisation enforcement."""

from __future__ import annotations

from fastapi.testclient import TestClient


def _create_assessment(client: TestClient, *, authorized: bool = False) -> str:
    response = client.post("/api/v1/assessments", json={"name": "Target Test Assessment"})
    assessment_id: str = response.json()["id"]
    if authorized:
        client.patch(f"/api/v1/assessments/{assessment_id}", json={"is_authorized": True})
    return assessment_id


def test_target_creation_blocked_without_authorization(auth_client: TestClient) -> None:
    assessment_id = _create_assessment(auth_client, authorized=False)

    response = auth_client.post(
        f"/api/v1/assessments/{assessment_id}/targets",
        json={"type": "domain", "value": "example.com"},
    )
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "scope_not_authorized"


def test_target_creation_succeeds_when_authorized(auth_client: TestClient) -> None:
    assessment_id = _create_assessment(auth_client, authorized=True)

    response = auth_client.post(
        f"/api/v1/assessments/{assessment_id}/targets",
        json={"type": "domain", "value": "example.com", "tags": ["external"]},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["value"] == "example.com"
    assert body["tags"] == ["external"]


def test_list_and_get_target(auth_client: TestClient) -> None:
    assessment_id = _create_assessment(auth_client, authorized=True)
    create_response = auth_client.post(
        f"/api/v1/assessments/{assessment_id}/targets",
        json={"type": "ip_address", "value": "203.0.113.10"},
    )
    target_id = create_response.json()["id"]

    list_response = auth_client.get(f"/api/v1/assessments/{assessment_id}/targets")
    assert list_response.status_code == 200
    assert any(item["id"] == target_id for item in list_response.json())

    get_response = auth_client.get(f"/api/v1/assessments/{assessment_id}/targets/{target_id}")
    assert get_response.status_code == 200
    assert get_response.json()["value"] == "203.0.113.10"


def test_delete_target(auth_client: TestClient) -> None:
    assessment_id = _create_assessment(auth_client, authorized=True)
    create_response = auth_client.post(
        f"/api/v1/assessments/{assessment_id}/targets",
        json={"type": "hostname", "value": "web01.internal"},
    )
    target_id = create_response.json()["id"]

    delete_response = auth_client.delete(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}"
    )
    assert delete_response.status_code == 204

    get_response = auth_client.get(f"/api/v1/assessments/{assessment_id}/targets/{target_id}")
    assert get_response.status_code == 404
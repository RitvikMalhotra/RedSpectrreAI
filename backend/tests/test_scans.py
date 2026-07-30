"""Tests for recon scan (job) endpoints, findings, and background execution.

Network calls are monkeypatched so tests run offline and deterministically -
hitting real DNS/HTTP/TLS from CI would be slow, flaky, and unnecessary.
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.models.finding import FindingCategory


def _create_authorized_target(client: TestClient) -> tuple[str, str]:
    assessment_response = client.post("/api/v1/assessments", json={"name": "Scan Test Assessment"})
    assessment_id = assessment_response.json()["id"]
    client.patch(f"/api/v1/assessments/{assessment_id}", json={"is_authorized": True})

    target_response = client.post(
        f"/api/v1/assessments/{assessment_id}/targets",
        json={"type": "domain", "value": "example.com"},
    )
    target_id = target_response.json()["id"]
    return assessment_id, target_id


@pytest.fixture(autouse=True)
def _mock_scanners(monkeypatch: pytest.MonkeyPatch) -> None:
    """Replace real network collectors with deterministic canned data."""
    monkeypatch.setattr(
        "app.services.recon_service.collect_dns_records",
        lambda hostname: [{"record_type": "A", "values": ["93.184.216.34"]}],
    )
    monkeypatch.setattr(
        "app.services.recon_service.collect_http_headers",
        lambda hostname: {
            "scheme": "https",
            "status_code": 200,
            "headers": {"server": "ECS"},
            "final_url": f"https://{hostname}/",
        },
    )
    monkeypatch.setattr(
        "app.services.recon_service.collect_tls_certificate",
        lambda hostname: {
            "subject_common_name": hostname,
            "issuer_common_name": "Test CA",
            "not_before": "Jan  1 00:00:00 2026 GMT",
            "not_after": "Jan  1 00:00:00 2027 GMT",
            "subject_alt_names": [hostname],
        },
    )


def test_scan_blocked_if_assessment_authorization_revoked(auth_client: TestClient) -> None:
    assessment_id, target_id = _create_authorized_target(auth_client)
    auth_client.patch(f"/api/v1/assessments/{assessment_id}", json={"is_authorized": False})

    response = auth_client.post(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}/scans"
    )
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "scope_not_authorized"


def test_start_scan_accepts_then_completes_in_background(auth_client: TestClient) -> None:
    assessment_id, target_id = _create_authorized_target(auth_client)

    start_response = auth_client.post(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}/scans"
    )
    assert start_response.status_code == 202
    job = start_response.json()
    assert job["job_type"] == "recon_basic"
    # 202 reflects the job's state at creation time, before the background task
    # runs - "pending" here is correct, not a race condition.
    assert job["status"] == "pending"

    # The background task has completed by the time TestClient returns control,
    # so a follow-up fetch reflects the final state.
    job_id = job["id"]
    get_response = auth_client.get(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}/scans/{job_id}"
    )
    assert get_response.json()["status"] == "completed"


def test_scan_creates_findings(auth_client: TestClient) -> None:
    assessment_id, target_id = _create_authorized_target(auth_client)
    auth_client.post(f"/api/v1/assessments/{assessment_id}/targets/{target_id}/scans")

    findings_response = auth_client.get(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}/findings"
    )
    assert findings_response.status_code == 200
    categories = {item["category"] for item in findings_response.json()}
    assert categories == {
        FindingCategory.DNS.value,
        FindingCategory.HTTP_HEADERS.value,
        FindingCategory.TLS_CERTIFICATE.value,
    }


def test_list_and_get_scan(auth_client: TestClient) -> None:
    assessment_id, target_id = _create_authorized_target(auth_client)
    create_response = auth_client.post(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}/scans"
    )
    job_id = create_response.json()["id"]

    list_response = auth_client.get(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}/scans"
    )
    assert list_response.status_code == 200
    assert any(item["id"] == job_id for item in list_response.json())

    get_response = auth_client.get(
        f"/api/v1/assessments/{assessment_id}/targets/{target_id}/scans/{job_id}"
    )
    assert get_response.status_code == 200
    assert get_response.json()["id"] == job_id
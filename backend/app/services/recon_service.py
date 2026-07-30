"""Recon orchestration: runs the pure-Python collectors and shapes their output
into Finding-ready payloads. Nmap-based port scanning is deliberately out of
scope for this milestone - see the roadmap comment in api/router.py.
"""

from __future__ import annotations

from typing import Any, TypedDict

from app.models.finding import FindingCategory
from app.scanners.dns_lookup import collect_dns_records
from app.scanners.http_headers import collect_http_headers
from app.scanners.tls_certificate import collect_tls_certificate


class FindingPayload(TypedDict):
    """One finding, shaped ready for Finding row construction."""

    category: FindingCategory
    title: str
    detail: str
    raw_data: Any


class ReconService:
    """Runs applicable collectors for a target and returns finding payloads."""

    def run(self, target_type: str, value: str) -> list[FindingPayload]:
        findings: list[FindingPayload] = []

        if target_type in ("domain", "hostname"):
            for record in collect_dns_records(value):
                values = record["values"]
                findings.append(
                    FindingPayload(
                        category=FindingCategory.DNS,
                        title=f"{record['record_type']} record",
                        detail=", ".join(values) if isinstance(values, list) else str(values),
                        raw_data=record,
                    )
                )

        headers = collect_http_headers(value)
        if headers is not None:
            findings.append(
                FindingPayload(
                    category=FindingCategory.HTTP_HEADERS,
                    title=f"HTTP response ({headers['scheme']}, {headers['status_code']})",
                    detail=f"Responded at {headers['final_url']}",
                    raw_data=headers,
                )
            )

        certificate = collect_tls_certificate(value)
        if certificate is not None:
            findings.append(
                FindingPayload(
                    category=FindingCategory.TLS_CERTIFICATE,
                    title=(
                        f"TLS certificate: {certificate.get('subject_common_name') or 'unknown'}"
                    ),
                    detail=(
                        f"Issued by {certificate.get('issuer_common_name')}, "
                        f"valid until {certificate.get('not_after')}"
                    ),
                    raw_data=certificate,
                )
            )

        return findings
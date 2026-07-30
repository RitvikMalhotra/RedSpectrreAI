"""HTTP header collection via a plain GET request."""

from __future__ import annotations

import httpx

TIMEOUT_SECONDS = 10


def collect_http_headers(hostname: str) -> dict[str, object] | None:
    """Fetch response headers over HTTPS, falling back to HTTP. None if both fail."""
    for scheme in ("https", "http"):
        try:
            response = httpx.get(
                f"{scheme}://{hostname}", timeout=TIMEOUT_SECONDS, follow_redirects=True
            )
        except httpx.HTTPError:
            continue
        return {
            "scheme": scheme,
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "final_url": str(response.url),
        }
    return None
"""TLS certificate inspection via a direct socket connection."""

from __future__ import annotations

import socket
import ssl
from typing import Any

TIMEOUT_SECONDS = 10
DEFAULT_PORT = 443


def _flatten_name(entries: Any) -> dict[str, str]:
    """Flatten the nested RDN structure ssl returns for subject/issuer.

    Typed loosely (Any) because Python's ssl stubs describe this field as
    possibly a bare string or several different tuple shapes depending on the
    certificate - narrower typing here would not reflect what the stdlib
    actually promises.
    """
    result: dict[str, str] = {}
    if not isinstance(entries, tuple):
        return result
    for rdn in entries:
        if not isinstance(rdn, tuple):
            continue
        for pair in rdn:
            if isinstance(pair, tuple) and len(pair) == 2:
                key, value = pair
                result[key] = value
    return result


def collect_tls_certificate(hostname: str, port: int = DEFAULT_PORT) -> dict[str, object] | None:
    """Connect and read the peer certificate. None if the connection or handshake fails."""
"""DNS record collection using dnspython. Pure network I/O, no admin rights required.

Falls back to a public resolver (Cloudflare, 1.1.1.1) if the system's configured
nameservers return nothing. This matters on machines running a VPN or DNS proxy
(e.g. Cloudflare WARP) where the OS-level resolver works but dnspython's direct
nameserver query does not - a real, environment-specific gap rather than a bug
in the lookup logic itself.
"""

from __future__ import annotations

import dns.exception
import dns.resolver

RECORD_TYPES = ("A", "AAAA", "MX", "NS", "TXT")
FALLBACK_NAMESERVERS = ["1.1.1.1", "8.8.8.8"]


def _build_resolver(nameservers: list[str] | None = None) -> dns.resolver.Resolver:
    resolver = dns.resolver.Resolver()
    resolver.timeout = 5
    resolver.lifetime = 5
    if nameservers:
        resolver.nameservers = nameservers
    return resolver


def _resolve_all(resolver: dns.resolver.Resolver, hostname: str) -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for record_type in RECORD_TYPES:
        try:
            answer = resolver.resolve(hostname, record_type)
        except (
            dns.resolver.NoAnswer,
            dns.resolver.NXDOMAIN,
            dns.resolver.NoNameservers,
            dns.exception.Timeout,
        ):
            continue
        records.append(
            {"record_type": record_type, "values": [str(item) for item in answer]}
        )
    return records


def collect_dns_records(hostname: str) -> list[dict[str, object]]:
    """Resolve common DNS record types for a hostname.

    Tries the system's configured resolver first; if that yields nothing at all
    (as can happen behind certain VPNs or DNS proxies), retries against a public
    fallback resolver before giving up.
    """
    records = _resolve_all(_build_resolver(), hostname)
    if records:
        return records
    return _resolve_all(_build_resolver(FALLBACK_NAMESERVERS), hostname)
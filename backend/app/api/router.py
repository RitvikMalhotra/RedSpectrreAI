"""Aggregate API router.

Each milestone registers its routers here, so the full surface of the API is
visible in one file.
"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.routes import assessments, auth, health, scans, targets

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(assessments.router)
api_router.include_router(targets.router)
api_router.include_router(scans.router)

# Milestone 3b (deferred): Nmap-based port scanning, WHOIS, host discovery,
# banner grabbing, technology fingerprinting - all require Npcap + admin rights
# on Windows, deliberately excluded from Milestone 3 to reduce setup risk.
# Milestone 4: ai analysis, ai conversations
# Milestone 6: notes, evidence, mitre, reports
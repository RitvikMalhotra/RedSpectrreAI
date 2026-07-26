"""Aggregate API router.

Each milestone registers its routers here, so the full surface of the API is
visible in one file.
"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.routes import assessments, auth, health, targets

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(assessments.router)
api_router.include_router(targets.router)

# Milestone 3: recon jobs, findings
# Milestone 4: ai analysis, ai conversations
# Milestone 6: notes, evidence, mitre, reports
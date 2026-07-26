"""Application error hierarchy.

Services raise these instead of ``HTTPException``. Translation to HTTP status
codes happens once, in the exception handlers, which keeps the service layer free
of web-framework concepts.
"""

from __future__ import annotations


class AppError(Exception):
    """Base class for all expected application errors."""

    status_code: int = 500
    error_code: str = "internal_error"

    def __init__(self, message: str, *, details: dict[str, object] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}


class NotFoundError(AppError):
    """A requested resource does not exist."""

    status_code = 404
    error_code = "not_found"


class ValidationError(AppError):
    """Input failed a business rule that Pydantic cannot express."""

    status_code = 422
    error_code = "validation_error"


class ConflictError(AppError):
    """The request conflicts with current state, e.g. a duplicate key."""

    status_code = 409
    error_code = "conflict"


class ExternalServiceError(AppError):
    """A dependency (AI provider, scanner, DNS resolver) failed."""

    status_code = 502
    error_code = "external_service_error"


class UnauthorizedError(AppError):
    """The request lacks valid authentication."""

    status_code = 401
    error_code = "unauthorized"


class ScopeNotAuthorizedError(ConflictError):
    """The target assessment has not been marked as authorised for testing."""

    error_code = "scope_not_authorized"
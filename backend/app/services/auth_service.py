"""Authentication service.

RedSpectre is a single-user, localhost-only tool, so authentication exists to
stop someone else with access to this machine from opening the app in a
browser - not to defend against a remote or multi-tenant threat model. A single
shared password, compared in constant time, plus a signed and expiring session
cookie, is proportionate to that threat. A full JWT access/refresh scheme would
add real complexity to solve a distributed-systems problem this application
does not have.
"""

from __future__ import annotations

import hmac

from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

from app.config.settings import Settings

SESSION_COOKIE_NAME = "redspectre_session"
_SESSION_SALT = "redspectre-session"


class AuthService:
    """Verifies the shared password and issues/validates session tokens."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._serializer = URLSafeTimedSerializer(settings.session_secret)

    def verify_password(self, password: str) -> bool:
        """Compare the supplied password against the configured one in constant time."""
        return hmac.compare_digest(password, self._settings.app_password)

    def create_session_token(self) -> str:
        """Issue a signed, timestamped session token."""
        return self._serializer.dumps({"authenticated": True}, salt=_SESSION_SALT)

    def verify_session_token(self, token: str) -> bool:
        """Validate a session token's signature and expiry."""
        max_age_seconds = self._settings.session_max_age_days * 86400
        try:
            data = self._serializer.loads(token, salt=_SESSION_SALT, max_age=max_age_seconds)
        except (BadSignature, SignatureExpired):
            return False
        return bool(data.get("authenticated"))
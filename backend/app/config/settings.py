"""Application settings.

All configuration enters the application here and nowhere else. No other module
reads environment variables directly. Settings are validated at import time so a
misconfigured deployment fails immediately instead of at first request.
"""

from __future__ import annotations

from enum import StrEnum
from functools import lru_cache
from pathlib import Path
from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

BACKEND_ROOT = Path(__file__).resolve().parents[2]


class Environment(StrEnum):
    """Deployment environment names."""

    DEVELOPMENT = "development"
    TESTING = "testing"
    PRODUCTION = "production"


class AIProvider(StrEnum):
    """Supported AI backends.

    The provider abstraction lands in Milestone 4; the setting is declared now so
    that configuration shape stays stable across milestones.
    """

    OLLAMA = "ollama"
    OPENAI = "openai"


class Settings(BaseSettings):
    """Typed, validated application configuration."""

    model_config = SettingsConfigDict(
        env_file=BACKEND_ROOT / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # -- Application ------------------------------------------------------
    app_name: str = "RedSpectre AI"
    environment: Environment = Environment.DEVELOPMENT
    debug: bool = True
    log_level: str = "INFO"

    # -- API --------------------------------------------------------------
    api_v1_prefix: str = "/api/v1"
    host: str = "127.0.0.1"
    port: int = 8000
    cors_origins: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["http://localhost:5173"]
    )

    # -- Database ---------------------------------------------------------
    database_url: str = "sqlite:///./redspectre.db"
    sql_echo: bool = False

    # -- AI ---------------------------------------------------------------
    ai_provider: AIProvider = AIProvider.OLLAMA
    ai_model: str = "llama3.1"
    ai_timeout_seconds: int = 120
    ai_cache_enabled: bool = True
    ollama_base_url: str = "http://localhost:11434"
    openai_api_key: str | None = None
    openai_base_url: str = "https://api.openai.com/v1"

    # -- Storage ----------------------------------------------------------
    storage_dir: Path = BACKEND_ROOT / "storage"
    max_upload_mb: int = 25

    @field_validator("cors_origins", mode="before")
    @classmethod
    def _split_cors_origins(cls, value: object) -> object:
        """Accept a comma-separated string from the environment."""
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value

    @field_validator("log_level")
    @classmethod
    def _validate_log_level(cls, value: str) -> str:
        allowed = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
        upper = value.upper()
        if upper not in allowed:
            raise ValueError(f"log_level must be one of {sorted(allowed)}")
        return upper

    @property
    def is_sqlite(self) -> bool:
        """True when the configured database is SQLite."""
        return self.database_url.startswith("sqlite")

    @property
    def is_production(self) -> bool:
        return self.environment is Environment.PRODUCTION

    def ensure_directories(self) -> None:
        """Create runtime directories that the application expects to exist."""
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    # -- Auth ---------------------------------------------------------------
    app_password: str = "changeme"
    session_secret: str = "dev-only-change-this-secret-before-real-use"
    session_max_age_days: int = 30

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached settings singleton.

    Cached so that the .env file is parsed once per process, and so that FastAPI
    dependency overrides in tests have a single, predictable target.
    """
    return Settings()
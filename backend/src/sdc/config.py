"""Application settings, loaded from environment variables (prefix ``SDC_``)."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SDC_", env_file=".env", extra="ignore")

    env: Literal["local", "dev", "prod"] = "local"
    aws_region: str = "us-east-1"

    # Which triage backend to use. "rules" runs offline with no AWS calls.
    classifier: Literal["rules", "bedrock"] = "rules"
    bedrock_model_id: str = "us.anthropic.claude-sonnet-4-20250514-v1:0"
    bedrock_max_tokens: int = 1024

    knowledge_base_id: str | None = None
    cors_origins: list[str] = ["http://localhost:5173"]


@lru_cache
def get_settings() -> Settings:
    return Settings()

"""Application settings, read from environment variables and the .env file."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All configuration in one validated object.

    Each field reads the environment variable with the same name in
    upper case: llm_model reads LLM_MODEL.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="forbid",
    )

    ollama_base_url: str = "http://localhost:11434"
    llm_model: str = "qwen3:4b"
    llm_num_gpu: int = Field(default=99, ge=0)
    llm_think: bool = False
    embedding_model: str = "nomic-embed-text"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"


@lru_cache
def get_settings() -> Settings:
    """Load the settings once and reuse the same object afterwards."""
    return Settings()
"""docintel: a local agentic RAG platform for regulatory documents."""

from docintel.config import get_settings


def main() -> None:
    """Entry point for the docintel command."""
    settings = get_settings()
    print(f"docintel will use {settings.llm_model} at {settings.ollama_base_url}")
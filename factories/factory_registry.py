"""Simple factory registry returning layer instances by name.

This is a scaffold that returns default implementations. Extend to return
type-specific implementations or mocks for testing.
"""
from typing import Any


def get_repository(name: str, config: dict = None) -> Any:
    """Return repository instance by name."""
    # Example: if name == 'ingest': return repositories.ingest_repository.IngestRepository()
    return None


def get_service(name: str, config: dict = None, seed: int = None) -> Any:
    """Return service instance by name."""
    return None


def get_renderer(name: str, config: dict = None) -> Any:
    """Return renderer by name (html, pdf_overlay, excel)."""
    return None


def get_classifier(name: str, config: dict = None) -> Any:
    """Return classifier implementation by name."""
    return None

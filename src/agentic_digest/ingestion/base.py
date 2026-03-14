"""Minimal adapter contract for future source-specific ingestion modules."""

from __future__ import annotations

from abc import ABC, abstractmethod

from agentic_digest.models.raw_post import RawPost
from agentic_digest.models.source import Source


class SourceAdapter(ABC):
    """Source-specific adapter interface used by later ingestion phases."""

    def __init__(self, source: Source) -> None:
        self.source = source

    @abstractmethod
    def discover_candidate_urls(self) -> list[str]:
        """Return candidate article URLs discovered for the source."""

    @abstractmethod
    def fetch_post(self, url: str) -> RawPost:
        """Fetch and return one raw post for a previously discovered URL."""

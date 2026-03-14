"""Shared enums used across the registry and ingestion boundaries."""

from enum import StrEnum


class SourceCategory(StrEnum):
    """Normalized source families used by the curated registry."""

    AI_LAB = "ai_lab"
    FRAMEWORK = "framework"
    CODING_AGENT = "coding_agent"
    PRACTITIONER = "practitioner"
    NEWSLETTER = "newsletter"


class IngestionMethod(StrEnum):
    """Discovery methods in priority order from the architecture."""

    FEED = "feed"
    INDEX = "index"
    CUSTOM = "custom"


class ExtractionMethod(StrEnum):
    """Article extraction methods reserved for later implementation phases."""

    HTTP = "http"
    CRAWL4AI = "crawl4ai"
    PLAYWRIGHT = "playwright"


class ImplementationStatus(StrEnum):
    """Tracks how far a source has progressed through onboarding."""

    PLANNED = "planned"
    DOSSIER_COMPLETE = "dossier_complete"
    ADAPTER_READY = "adapter_ready"
    IMPLEMENTED = "implemented"

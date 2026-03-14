"""Raw discovered posts before normalization or relevance decisions exist."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import AnyHttpUrl, BaseModel, ConfigDict, Field

from agentic_digest.enums import ExtractionMethod
from agentic_digest.models.source import SourceId


class RawPost(BaseModel):
    """A discovered article plus whatever raw metadata extraction produced."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    source_id: SourceId
    url: AnyHttpUrl
    discovered_at: datetime
    title_raw: str | None = None
    author_raw: str | None = None
    published_at_raw: str | None = None
    content_raw: str | None = None
    content_markdown: str | None = None
    metadata_raw: dict[str, Any] = Field(default_factory=dict)
    extraction_method: ExtractionMethod | None = None
    fetch_status: str = "discovered"

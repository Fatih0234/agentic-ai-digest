"""Typed source registry entries with strict validation for active sources."""

from __future__ import annotations

import re
from typing import Annotated

from pydantic import AnyHttpUrl, BaseModel, ConfigDict, Field, StringConstraints, model_validator

from agentic_digest.enums import ImplementationStatus, IngestionMethod, SourceCategory

SourceId = Annotated[
    str,
    StringConstraints(
        pattern=r"^[a-z0-9]+(?:_[a-z0-9]+)*$",
        min_length=1,
        strip_whitespace=True,
    ),
]

_SNAKE_CASE_PATTERN = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*$")


class Source(BaseModel):
    """A declarative source definition loaded from the registry."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    source_id: SourceId
    display_name: Annotated[str, StringConstraints(min_length=1)]
    category: SourceCategory
    base_url: AnyHttpUrl
    blog_index_url: AnyHttpUrl | None = None
    feed_url: AnyHttpUrl | None = None
    preferred_method: IngestionMethod | None = None
    fallback_method: IngestionMethod | None = None
    active: bool = False
    implementation_status: ImplementationStatus = ImplementationStatus.PLANNED
    notes: str | None = Field(default=None, description="Operator-facing source notes.")
    rate_limit_notes: str | None = Field(
        default=None,
        description="Crawl precautions or rate-limit guidance for future adapters.",
    )

    @model_validator(mode="after")
    def validate_active_requirements(self) -> Source:
        if not _SNAKE_CASE_PATTERN.fullmatch(self.source_id):
            msg = "source_id must use snake_case"
            raise ValueError(msg)

        if not self.active:
            return self

        if self.feed_url is None and self.blog_index_url is None:
            msg = "active sources must define at least one discovery URL"
            raise ValueError(msg)

        if self.preferred_method is None or self.fallback_method is None:
            msg = "active sources must define preferred and fallback ingestion methods"
            raise ValueError(msg)

        if self.preferred_method == self.fallback_method:
            msg = "active sources must use distinct preferred and fallback methods"
            raise ValueError(msg)

        if self.implementation_status is ImplementationStatus.PLANNED:
            msg = "active sources cannot remain in planned status"
            raise ValueError(msg)

        return self

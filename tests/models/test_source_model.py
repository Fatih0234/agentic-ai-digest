from __future__ import annotations

import pytest
from pydantic import ValidationError

from agentic_digest.enums import ImplementationStatus, IngestionMethod, SourceCategory
from agentic_digest.models.source import Source


def test_active_sources_require_discovery_urls() -> None:
    with pytest.raises(ValidationError):
        Source(
            source_id="test_source",
            display_name="Test Source",
            category=SourceCategory.AI_LAB,
            base_url="https://example.com",
            preferred_method=IngestionMethod.FEED,
            fallback_method=IngestionMethod.INDEX,
            active=True,
            implementation_status=ImplementationStatus.ADAPTER_READY,
        )


def test_active_sources_cannot_remain_planned() -> None:
    with pytest.raises(ValidationError):
        Source(
            source_id="test_source",
            display_name="Test Source",
            category=SourceCategory.AI_LAB,
            base_url="https://example.com",
            feed_url="https://example.com/feed.xml",
            preferred_method=IngestionMethod.FEED,
            fallback_method=IngestionMethod.INDEX,
            active=True,
            implementation_status=ImplementationStatus.PLANNED,
        )


def test_inactive_stubs_can_omit_discovery_fields() -> None:
    source = Source(
        source_id="registry_stub",
        display_name="Registry Stub",
        category=SourceCategory.PRACTITIONER,
        base_url="https://example.com",
        active=False,
        implementation_status=ImplementationStatus.PLANNED,
    )

    assert source.blog_index_url is None
    assert source.feed_url is None


def test_source_ids_must_use_snake_case() -> None:
    with pytest.raises(ValidationError):
        Source(
            source_id="Bad-Id",
            display_name="Bad Id",
            category=SourceCategory.PRACTITIONER,
            base_url="https://example.com",
        )

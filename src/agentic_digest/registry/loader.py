"""Load and validate source registry entries from packaged YAML."""

from __future__ import annotations

from importlib.resources import files
from pathlib import Path

import yaml
from pydantic import TypeAdapter

from agentic_digest.models.source import Source

_REGISTRY_RESOURCE = files("agentic_digest.registry").joinpath("sources.yaml")
_SOURCE_LIST_ADAPTER = TypeAdapter(list[Source])


def load_sources(path: str | Path | None = None) -> list[Source]:
    """Load all source definitions from the packaged registry or a custom file."""

    if path is None:
        raw_text = _REGISTRY_RESOURCE.read_text(encoding="utf-8")
    else:
        raw_text = Path(path).read_text(encoding="utf-8")

    payload = yaml.safe_load(raw_text) or []
    if not isinstance(payload, list):
        msg = "registry payload must be a list of source mappings"
        raise TypeError(msg)

    return _SOURCE_LIST_ADAPTER.validate_python(payload)


def load_active_sources(path: str | Path | None = None) -> list[Source]:
    """Return only currently active source definitions."""

    return [source for source in load_sources(path=path) if source.active]

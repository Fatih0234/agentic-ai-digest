from __future__ import annotations

from pathlib import Path

from agentic_digest.registry import load_active_sources, load_sources

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_registry_loads_all_curated_sources() -> None:
    sources = load_sources()

    assert len(sources) == 21
    assert len({source.source_id for source in sources}) == 21


def test_registry_marks_only_three_pilot_sources_active() -> None:
    active_sources = load_active_sources()

    assert {source.source_id for source in active_sources} == {
        "openai",
        "langchain",
        "simon_willison",
    }


def test_active_sources_have_matching_dossiers() -> None:
    for source in load_active_sources():
        dossier_path = REPO_ROOT / "docs" / "source-dossiers" / f"{source.source_id}.md"
        assert dossier_path.exists(), f"Missing dossier for active source: {source.source_id}"

# Agentic AI Daily Digest

Phase 1 foundation scaffold for a private, archive-first daily digest bot focused on agentic AI sources.

## Setup

```bash
uv sync
uv run pytest
```

## Current scope

This repository currently contains the minimum foundation needed to onboard sources safely:

- typed source and raw-post models
- a declarative source registry with 21 curated entries
- three verified pilot source dossiers
- a minimal ingestion adapter contract
- registry and model validation tests

## Why the new files exist

| Path | Purpose |
| --- | --- |
| `docs/plans/2026-03-14-phase1-foundations.md` | Records the execution plan required by the repo workflow. |
| `docs/source-dossiers/` | Stores one operational contract per source before adapter code exists. |
| `src/agentic_digest/models/` | Defines typed boundaries for registry entries and discovered posts. |
| `src/agentic_digest/registry/` | Keeps source configuration declarative and loadable from one place. |
| `src/agentic_digest/ingestion/base.py` | Freezes the adapter interface before source-specific parsing starts. |
| `tests/` | Validates the registry contract and leaves fixture slots for future parser tests. |

## Next milestone

Phase 2 should implement concrete adapters for the three pilot sources using the dossier and registry contracts added here.

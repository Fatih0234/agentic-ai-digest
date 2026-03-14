# Phase 1 Foundations Execution Plan

## Goal

Create the smallest reliable foundation for source onboarding: package metadata, typed core models, a source registry, dossier scaffolding, and validation tests.

## Current state

- The repository started as docs-only.
- There was no Python package, registry, test suite, or source dossier structure.
- The workspace is not initialized as a git repository, so the plan cannot assume commits or branches.

## Target state

- `uv sync` creates a working local environment and lockfile.
- The repo exposes typed `Source` and `RawPost` models.
- A registry file declares all 21 PRD sources, with only three pilot sources active.
- Pilot dossiers exist for OpenAI, LangChain, and Simon Willison.
- A minimal adapter contract exists, but no concrete source adapters do.
- `uv run pytest` passes registry and model validation tests.

## Constraints

- Keep the phase scoped to onboarding foundations only.
- Do not implement live fetching, parsing, or delivery logic.
- Prefer deterministic configuration and typed validation over placeholder abstractions.
- Keep source-specific behavior in dossiers, not scattered through code.

## Implementation steps

1. Add project metadata and a minimal `uv`-friendly Python package configuration.
2. Create the package skeleton for enums, models, registry loading, and ingestion interfaces.
3. Seed the registry with all curated sources and mark only the three pilot sources active.
4. Add the dossier template plus three verified pilot dossiers.
5. Add tests that enforce source ID shape, active-source completeness, registry counts, and dossier presence.
6. Run `uv sync` and `uv run pytest` to lock dependencies and validate the scaffold.

## Validation steps

- Run `uv sync`.
- Run `uv run pytest`.
- Confirm the registry loads 21 sources with exactly 3 active pilot entries.
- Confirm each active pilot source has a matching dossier file.

## Rollback and failure notes

- If dependency resolution fails, keep the dependency set minimal and avoid adding ingestion libraries in this phase.
- If a source URL changes, update the dossier and registry entry before any adapter code is written.
- If registry validation becomes too strict for inactive stubs, loosen only the inactive-path rules and keep active-source checks strict.

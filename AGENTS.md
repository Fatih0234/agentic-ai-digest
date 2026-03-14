# AGENTS.md

## Purpose
This repository is a **personal, private daily digest bot** for staying current on agentic AI.

The product goal is simple:
- monitor a curated set of high-signal sources
- fetch new posts reliably
- filter for relevant agentic AI content
- generate concise structured summaries
- produce one daily digest with a short end-of-report wrap-up

This is **not** a public SaaS, not a general news crawler, and not a multi-agent orchestration experiment.

---

## Product context
Read these files before making significant changes:
- `PRD.md`
- `architecture.md`
- `docs/source-dossiers/` when present
- `docs/runbooks/` when present
- `docs/prompts/` when present

If these docs and the code diverge, prefer the docs unless the user explicitly asked for a change.

---

## How to work in this repo

### Default behavior
For anything non-trivial, **plan first** before editing code.

Use Plan mode or produce a written plan that includes:
1. what you inspected
2. assumptions and risks
3. files to change
4. tests to add or update
5. what “done” means

Do not jump straight into implementation when the task is ambiguous, architectural, or source-specific.

### Planning expectation
Use a plan whenever the task involves any of the following:
- onboarding a new source
- changing schemas
- modifying the daily run pipeline
- introducing new dependencies
- changing summarization or ranking logic
- touching delivery logic
- changing storage or migrations
- making broad refactors

### ExecPlan rule
For multi-step or multi-hour work, create a markdown execution plan under `docs/plans/`.
Suggested filename pattern:
- `docs/plans/YYYY-MM-DD-<short-task-name>.md`

An execution plan should contain:
- goal
- current state
- target state
- constraints
- implementation steps
- validation steps
- rollback/failure notes

---

## Engineering principles
1. Prefer deterministic pipelines over autonomous agent loops.
2. Prefer typed schemas over ad hoc dictionaries.
3. Prefer small source adapters over one giant scraping layer.
4. Prefer RSS/feed ingestion first.
5. Prefer index-page extraction second.
6. Use custom parsing only when justified.
7. Keep the system archive-first so digests can be regenerated.
8. Build for reliability and maintainability over cleverness.

---

## Source ingestion rules
Every source should follow this priority order:
1. RSS/feed if available
2. structured blog index page
3. custom parser only if justified

Before implementing a new source adapter, first create or update a source dossier in:
- `docs/source-dossiers/<source_id>.md`

A source dossier should document:
- source name
- category
- base URL
- blog index URL
- feed URL if present
- preferred ingestion method
- fallback ingestion method
- article URL patterns
- metadata extraction strategy
- content extraction strategy
- dynamic rendering / anti-bot notes
- parsing caveats
- last verified date
- implementation status

Do **not** scatter site-specific logic across unrelated modules.

---

## Preferred stack
- Python 3.11+
- `uv` for environment and dependency management
- Pydantic v2 for typed schemas
- `httpx` for lightweight fetching
- RSS/Atom parsing where applicable
- Crawl4AI for structured crawling / extraction
- Playwright only when needed for dynamic pages
- SQLite for v1 persistence unless the user explicitly asks for Postgres
- `pytest` for tests

Avoid introducing heavy frameworks unless they clearly simplify the design.

---

## Repository expectations
Expected repository layout:

```text
src/agentic_digest/
docs/source-dossiers/
docs/prompts/
docs/runbooks/
tests/
```

Keep responsibilities separated:
- `ingestion/` fetches and extracts
- `normalize/` cleans and standardizes
- `filter/` decides relevance
- `summarize/` creates structured summaries and wrap-ups
- `rank/` orders items for the digest
- `compose/` builds final output
- `delivery/` sends output
- `storage/` persists state and run metadata
- `orchestration/` coordinates the daily pipeline

---

## Coding conventions
- Use small, composable functions.
- Prefer explicit names over short clever names.
- Add type hints to public functions.
- Use Pydantic models for important boundaries.
- Avoid hidden global state.
- Prefer pure transformation functions where practical.
- Keep I/O boundaries explicit.
- Keep source-specific selectors/parsing logic isolated in source adapters.
- Log failures with enough context to debug a single source quickly.

### Error handling
- Fail gracefully per source where possible.
- One broken source must not break the entire daily run.
- Persist run status and per-source failure state.
- Make retries targeted, not global.

---

## Testing expectations
Add or update tests when you change:
- source parsing
- normalization logic
- deduplication logic
- relevance filtering
- summarization formatting
- digest composition

Minimum useful test coverage:
- parser fixture test for each non-trivial source adapter
- normalization tests for metadata edge cases
- digest composition snapshot or structured output test

When you add a source adapter, include:
- at least one fixture from a representative page or feed entry
- one parser test that proves title/date/url extraction works

---

## Commands
Prefer `uv` commands.

Typical commands:

```bash
uv sync
uv run pytest
uv run python -m agentic_digest.cli.main --help
```

If linting or formatting tools are added later, document and use them consistently.

Do not invent commands that do not exist. Add them to the repo before relying on them.

---

## Delivery quality bar
A task is not done just because code compiles.

A task is done when relevant items below are satisfied:
- code is consistent with `PRD.md` and `architecture.md`
- changed behavior is tested or otherwise validated
- docs are updated if the behavior or workflow changed
- the implementation is scoped to v1 needs
- no unnecessary complexity was introduced

For pipeline changes, explain:
- what changed
- why it changed
- how it was validated
- what risks remain

---

## Anti-goals
Do not drift into these without explicit instruction:
- public SaaS features
- auth and multi-user preference systems
- vector search and RAG before digest quality is proven
- multi-agent orchestration for routine pipeline steps
- a dashboard-first rewrite
- scraping every possible site
- real-time alerting as the main delivery mode

---

## Good task patterns for this repo
Good:
- “Create dossiers for the first five sources and propose ingestion strategies.”
- “Implement RSS-based ingestion for Anthropic and OpenAI with tests.”
- “Add normalized post schema and persistence layer for deduplication.”
- “Build digest composition from structured summaries.”
- “Add Discord webhook delivery with a dry-run mode.”

Less good:
- “Build the whole product end to end in one pass.”
- “Add every source now.”
- “Use agents to decide everything dynamically.”

---

## Communication style when working
When reporting progress:
- be direct
- surface assumptions
- call out risks and unknowns
- suggest a narrower path if scope is expanding
- prefer concrete next steps over vague commentary

If a task is underdefined, tighten the scope before implementing.

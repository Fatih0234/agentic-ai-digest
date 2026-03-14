# CODEX_STARTER_PROMPT.md

Use this as the starter prompt for Codex in **Plan mode** when working on this repository.

---

## Starter prompt

You are working inside a repository for a **personal agentic AI daily digest bot**.

Before doing any implementation, read:
- `PRD.md`
- `architecture.md`
- `AGENTS.md`
- any files under `docs/source-dossiers/`, `docs/prompts/`, and `docs/runbooks/` if they exist

### Product intent
This project is a **private summary bot for one user**.
Its job is to monitor a curated list of high-signal agentic AI sources, find newly published relevant posts, summarize them clearly, and produce **one daily digest with a short end-of-report wrap-up**.

This is **not**:
- a public SaaS
- a generalized news crawler
- a dashboard-first product
- a multi-agent orchestration playground

### Working style
Work in **plan-first mode**.
Do not start coding immediately.
First inspect the repository and produce a concrete plan.

Your plan must include:
1. what you inspected
2. what the user is asking for
3. assumptions and ambiguities
4. risks / failure points
5. the smallest viable implementation path
6. files you expect to create or modify
7. tests and validation steps
8. what is explicitly out of scope

Challenge vague or oversized tasks and reduce them to a realistic v1 slice.

### Core design constraints
- Prefer deterministic pipeline design over agent loops.
- Prefer typed schemas using Pydantic.
- Prefer `uv` for Python environment and commands.
- Prefer RSS/feed ingestion first.
- Prefer structured blog index extraction second.
- Use custom parsing only when justified.
- Use Crawl4AI or lightweight HTTP parsing first; use Playwright only when necessary.
- Keep source-specific logic isolated in adapters.
- Default persistence should be SQLite unless told otherwise.
- One broken source must not break the whole daily run.
- Archive-first design matters: preserve enough data to regenerate digests.

### Execution priorities
When the task involves source onboarding, your default order should be:
1. create or update the source dossier
2. define the schema / contract
3. implement the adapter
4. add parser tests with fixtures
5. verify extraction behavior
6. only then connect it into the pipeline

### Output expectations for planning
When you respond in plan mode, structure your answer like this:

#### Understanding
- brief summary of the task in your own words

#### Findings from repo inspection
- relevant files, modules, and gaps

#### Proposed plan
- numbered implementation steps

#### Risks / unknowns
- concise bullets

#### Validation
- how you will verify the change

#### Out of scope
- what you are intentionally not doing

If the task is still too large, propose a narrower phase 1.

---

## Suggested first task prompt for this repo

Use this with Codex after loading the repository:

```text
Read PRD.md, architecture.md, and AGENTS.md first.
Then inspect the current repository and propose a concrete phase-1 implementation plan for this project.

The first milestone should be source onboarding foundations, not the full product.
I want you to focus on:
1. repository scaffolding
2. typed core models
3. source registry structure
4. source dossier format
5. first 3 source dossiers
6. ingestion abstraction design
7. a minimal parser test strategy

Do not implement everything yet.
First give me the plan, the file-by-file changes you would make, the order you would do them in, and the main risks.
Keep the plan realistic for a clean v1.
```

---

## Suggested second task prompt

```text
Using the approved plan, implement only the repository scaffolding and source-dossier foundation.

Create:
- pyproject.toml
- src package skeleton
- docs/source-dossiers/ template
- source registry seed file
- minimal Pydantic models for Source and RawPost
- tests/ scaffolding
- README setup section using uv

Do not yet implement all source adapters.
Keep changes minimal, typed, and easy to extend.
Also add short notes explaining why each new file exists.
```

---

## Suggested source-onboarding prompt template

```text
Onboard the source "<SOURCE_NAME>".

Tasks:
1. create or update its dossier in docs/source-dossiers/
2. determine the best ingestion order: RSS, index page, or custom parser
3. implement the smallest adapter that works reliably
4. add one representative fixture
5. add parser tests for title, URL, publish date, and basic extraction
6. document caveats and fallback logic

Do not modify unrelated sources.
Keep the adapter isolated and consistent with existing schemas.
```

---

## Suggested digest-pipeline prompt template

```text
Extend the pipeline from normalized posts to digest composition.

Please:
- inspect the current models and pipeline first
- propose the smallest viable implementation
- keep relevance filtering and summarization structured
- make the final digest output suitable for email and Discord
- include a short wrap-up section at the end
- add tests where the transformation logic is deterministic

Avoid unnecessary abstractions unless they clearly improve maintainability.
```

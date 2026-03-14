# architecture.md

# Agentic AI Daily Digest — v1 Architecture

## 1. Architecture intent

This document describes a practical v1 architecture for a personal daily summary bot that tracks a curated set of agentic AI sources and delivers a single daily digest.

The design goal is not maximum scale. The design goal is:
- reliable daily operation
- low maintenance burden
- clean source-by-source extensibility
- strong typing and predictable pipeline behavior

The architecture deliberately avoids unnecessary multi-agent complexity. This system is best modeled as a staged content pipeline.

---

## 2. Core architectural principles

1. Prefer structured ingestion over brittle scraping.
2. Prefer typed schemas over ad hoc dictionaries.
3. Prefer small isolated source adapters over one giant spider.
4. Prefer a deterministic pipeline over autonomous agent loops.
5. Prefer archive-first design so digests can be regenerated if needed.
6. Prefer easy local operation first, then optional deployment.

---

## 3. Proposed stack

## Language and runtime
- Python 3.11+
- uv for dependency and environment management

## Data modeling and config
- Pydantic v2 for schemas and validation
- pydantic-settings for environment-based configuration

## Web ingestion
- RSS/Atom parsing where available
- Crawl4AI for structured crawling and markdown/text extraction
- Playwright as fallback for JavaScript-heavy or difficult pages
- httpx for lightweight HTTP fetching where full browser automation is unnecessary
- BeautifulSoup or selectolax for simple HTML parsing if needed

## Scheduling
- cron for simplest local schedule, or
- APScheduler if scheduling is managed within the app

## Persistence
Recommended v1 default:
- SQLite for simplicity and portability

Optional later:
- Postgres if the archive grows or deployment becomes more serious

## Delivery
- email provider integration or SMTP
- Discord webhook integration

## Logging and observability
- structured logging
- run status tracking in database
- per-source fetch status

## Testing
- pytest
- snapshot or fixture-based parser tests

---

## 4. High-level system design

```text
Source Registry
    ↓
Discovery & Ingestion Layer
    ↓
Normalization Layer
    ↓
Deduplication Layer
    ↓
Relevance Filtering Layer
    ↓
Summarization & Tagging Layer
    ↓
Ranking & Digest Composition Layer
    ↓
Delivery Layer
    ↓
Archive / Run Logs
```

Each stage should have explicit inputs and outputs with typed schemas.

---

## 5. Source strategy

## Curated source groups
### AI labs
- Anthropic
- OpenAI
- Google DeepMind
- Meta AI
- Cohere

### Framework blogs
- Hugging Face
- LangChain
- LlamaIndex
- Microsoft AutoGen / Agent Framework
- CrewAI

### Coding-agent blogs
- GitHub
- Cursor
- Replit
- Cognition Labs / Devin
- Sourcegraph / Amp

### Practitioner voices
- Simon Willison
- Lilian Weng
- Eugene Yan
- Jason Liu
- Sebastian Raschka
- The Batch / DeepLearning.AI

## Ingestion priority order
For every source, use this order:
1. RSS/feed if available
2. structured blog index page
3. custom parser only if justified

This order should be encoded into each source adapter.

---

## 6. First milestone: source integration dossiers

Before implementing all source fetchers, create a dossier for each source.

### Purpose
A dossier is the operational contract for a source.

### Fields per dossier
- source_id
- display_name
- category
- base_url
- blog_index_url
- feed_url if present
- preferred_ingestion_method
- fallback_ingestion_method
- article URL patterns
- content extraction strategy
- metadata extraction strategy
- anti-bot or dynamic rendering notes
- parsing caveats
- last verified date
- implementation status

### Why this matters
This avoids random scraping logic spread across the codebase and gives Codex a stable specification for each source.

---

## 7. Recommended repository structure

```text
agentic-ai-digest/
├─ pyproject.toml
├─ uv.lock
├─ .env.example
├─ README.md
├─ PRD.md
├─ architecture.md
├─ docs/
│  ├─ source-dossiers/
│  │  ├─ anthropic.md
│  │  ├─ openai.md
│  │  ├─ deepmind.md
│  │  └─ ...
│  ├─ prompts/
│  │  ├─ relevance_filter.md
│  │  ├─ post_summary.md
│  │  └─ daily_wrapup.md
│  └─ runbooks/
│     ├─ local-setup.md
│     ├─ source-onboarding.md
│     └─ failure-recovery.md
├─ src/
│  └─ agentic_digest/
│     ├─ __init__.py
│     ├─ config.py
│     ├─ logging.py
│     ├─ enums.py
│     ├─ models/
│     │  ├─ source.py
│     │  ├─ raw_post.py
│     │  ├─ normalized_post.py
│     │  ├─ summary.py
│     │  ├─ digest.py
│     │  └─ run.py
│     ├─ registry/
│     │  └─ sources.yaml
│     ├─ ingestion/
│     │  ├─ base.py
│     │  ├─ rss.py
│     │  ├─ crawl.py
│     │  ├─ playwright_fetch.py
│     │  └─ adapters/
│     │     ├─ anthropic.py
│     │     ├─ openai.py
│     │     ├─ langchain.py
│     │     └─ ...
│     ├─ normalize/
│     │  └─ posts.py
│     ├─ filter/
│     │  └─ relevance.py
│     ├─ summarize/
│     │  ├─ post_summarizer.py
│     │  ├─ tagger.py
│     │  └─ wrapup.py
│     ├─ rank/
│     │  └─ digest_ranker.py
│     ├─ compose/
│     │  └─ digest_builder.py
│     ├─ delivery/
│     │  ├─ email.py
│     │  └─ discord.py
│     ├─ storage/
│     │  ├─ db.py
│     │  ├─ repositories.py
│     │  └─ migrations/
│     ├─ orchestration/
│     │  └─ daily_run.py
│     └─ cli/
│        └─ main.py
├─ tests/
│  ├─ ingestion/
│  ├─ normalize/
│  ├─ summarize/
│  └─ fixtures/
└─ data/
   ├─ raw/
   ├─ normalized/
   └─ digests/
```

---

## 8. Data model overview

## Source model
Represents a configured content source.

Suggested fields:
- source_id
- display_name
- category
- base_url
- blog_index_url
- feed_url
- preferred_method
- fallback_method
- active
- notes

## RawPost model
Represents a discovered article before normalization.

Suggested fields:
- source_id
- discovered_at
- url
- title_raw
- author_raw
- published_at_raw
- content_raw
- content_markdown
- metadata_raw
- fetch_method
- fetch_status

## NormalizedPost model
Represents a common validated article record.

Suggested fields:
- post_id
- source_id
- canonical_url
- title
- author
- published_at
- category
- content_text
- content_markdown
- content_hash
- is_relevant
- relevance_reason
- tags

## PostSummary model
Suggested fields:
- post_id
- summary_short
- why_it_matters
- tags
- confidence
- summarized_at

## DailyDigest model
Suggested fields:
- digest_date
- included_post_ids
- digest_markdown
- wrapup_text
- delivery_channels
- generated_at

## Run model
Suggested fields:
- run_id
- started_at
- finished_at
- run_status
- source_statuses
- posts_discovered
- posts_included
- errors

---

## 9. Pipeline stages in detail

## Stage 1: Source discovery
Goal: discover candidate posts from each source.

### Responsibilities
- fetch RSS feed entries when available
- fetch structured blog index pages when feeds are absent or incomplete
- identify candidate article URLs
- avoid rediscovering previously seen URLs

### Notes
This stage should not attempt deep summarization. It should only discover candidates and enough metadata to decide whether full extraction is needed.

---

## Stage 2: Content extraction
Goal: fetch the article and extract usable text.

### Extraction strategy ladder
1. lightweight HTTP + parser
2. Crawl4AI structured extraction
3. Playwright fallback

### Output
A RawPost with extracted markdown/text and metadata.

### Anti-fragility notes
- per-source selectors should be isolated
- extraction should record which method succeeded
- failures should not stop the whole daily run

---

## Stage 3: Normalization
Goal: convert messy per-source data into a common typed schema.

### Tasks
- clean titles
- parse dates into a consistent timezone-aware format
- normalize authors when available
- canonicalize URLs
- compute content hash
- validate required fields

Normalization errors should be explicit and logged.

---

## Stage 4: Deduplication
Goal: avoid duplicate entries.

### Dedup signals
- canonical URL
- normalized title similarity
- content hash

### Why needed
Some sources republish, cross-post, or update index content in ways that can produce duplicates across runs.

---

## Stage 5: Relevance filtering
Goal: include only posts that belong in the digest.

### Approach
Use a two-level approach:

#### Rule-based first pass
Fast filters for:
- source whitelist
- title keywords
- tag/category hints
- exclusion of obvious off-topic pages

#### LLM-assisted second pass
For uncertain cases, classify relevance into:
- relevant
- maybe relevant
- not relevant

### Output
- is_relevant
- relevance_reason
- optional topical tags

### Principle
Do not send everything just because it is new.

---

## Stage 6: Summarization and tagging
Goal: turn included posts into structured digest entries.

### Per-post output
- 2 to 5 bullet point or short paragraph summary
- why it matters
- tags
- optional reading priority

### Prompt goals
- emphasize clarity over hype
- avoid filler language
- mention concrete technical ideas when present
- preserve uncertainty when a post is marketing-heavy or vague

---

## Stage 7: Ranking
Goal: order posts in the digest.

### Suggested ranking factors
- source priority
- technical depth
- novelty
- practical relevance to agentic AI builders
- cross-source theme alignment

### Simpler v1 option
A weighted scoring system is enough. Avoid overly complex ranking models.

---

## Stage 8: Daily wrap-up generation
Goal: provide a useful synthesis at the end.

### Wrap-up content
- top 2 to 4 themes
- what changed today that matters
- what seems incremental
- what is most worth reading fully

This section is the “daily wrap-up” layer the user requested.

---

## Stage 9: Delivery
Goal: send the digest.

### Supported channels
- email
- Discord webhook

### Delivery requirements
- digest rendered in readable Markdown or HTML
- channel-specific formatting adapters
- delivery success/failure logs

---

## Stage 10: Archive and observability
Goal: make the system inspectable and reusable.

### Archive contents
- source definitions
- discovered raw posts
- normalized posts
- summaries
- final digests
- run logs

### Why it matters
The archive makes it possible to:
- debug failures
- regenerate digests
- build weekly reports later
- search older content in future versions

---

## 10. Configuration design

Use pydantic-settings for environment-driven configuration.

### Example config groups
- app settings
- scheduler settings
- LLM settings
- email settings
- Discord settings
- database settings
- browser settings

### Example environment variables
- APP_ENV
- DATABASE_URL
- OPENAI_API_KEY or other LLM provider keys
- DISCORD_WEBHOOK_URL
- SMTP_HOST
- SMTP_USER
- SMTP_PASSWORD
- DAILY_DIGEST_CRON

---

## 11. Registry design

Use a source registry file such as YAML for source configuration.

### Example source registry fields
```yaml
- source_id: anthropic
  display_name: Anthropic
  category: ai_lab
  base_url: "..."
  blog_index_url: "..."
  feed_url: null
  preferred_method: rss
  fallback_method: crawl
  active: true
```

### Why registry-first matters
- source definitions are declarative
- easier to add or disable sources
- fewer hardcoded values inside adapters

---

## 12. Adapter pattern

Each source should have its own adapter class or module.

### Base adapter responsibilities
- discover candidate URLs
- fetch and extract content
- emit RawPost records

### Why adapters matter
A per-source adapter keeps source-specific rules isolated so that one site change does not contaminate the rest of the pipeline.

---

## 13. Prompt and LLM design

The LLM should be used selectively, not everywhere.

## Recommended uses
- relevance decisions for ambiguous cases
- per-post summaries
- end-of-digest synthesis

## Avoid using the LLM for
- discovery
- deterministic parsing
- canonicalization
- deduplication

## Prompt assets to store in version control
- relevance filter prompt
- summary prompt
- wrap-up prompt
- tagging prompt

### Prompt versioning
Every generated summary or digest should store:
- prompt version
- model name
- generation timestamp

This helps later evaluation.

---

## 14. Storage design

### Recommended v1 database entities
- sources
- posts_raw
- posts_normalized
- summaries
- digests
- runs
- deliveries

### Recommended file artifacts
- rendered digest markdown
- sample raw HTML fixtures for parser tests

---

## 15. Scheduling design

## Recommended local-first approach
Use cron to call a CLI command once per day.

Example flow:
1. run discovery
2. extract new content
3. normalize and deduplicate
4. relevance filter
5. summarize included posts
6. build digest
7. deliver digest
8. persist logs and artifacts

### CLI commands to support
- `digest sources validate`
- `digest run daily`
- `digest run source <source_id>`
- `digest backfill --days 7`
- `digest deliver --date YYYY-MM-DD`

---

## 16. Error handling strategy

### Principles
- one broken source should not fail the full daily digest
- extraction failures must be visible in run logs
- partial digests are acceptable if clearly logged

### Failure classes
- discovery failure
- extraction failure
- normalization failure
- LLM generation failure
- delivery failure

### Strategy
- retry cheap steps where sensible
- record structured errors
- continue on source-local failure
- optionally include a hidden operator note in logs, not the user-facing digest

---

## 17. Testing strategy

## Unit tests
- normalization logic
- relevance rule filters
- digest composition
- URL canonicalization

## Adapter tests
- fixture-based parser tests for each source
- test index discovery selectors
- test content extraction selectors

## Integration tests
- single-source end-to-end run
- full daily run with mocked LLM and delivery channels

### Recommended fixtures
Store representative HTML snippets or saved content from each source for stable tests.

---

## 18. Observability and review

### Log per run
- total sources attempted
- successful sources
- failed sources
- candidate posts discovered
- posts extracted
- posts included in digest
- delivery status

### Manual review loop during early iterations
For the first phase, inspect daily outputs and refine:
- source adapters
- relevance rules
- summary prompts
- ranking logic

This is essential. Digest quality will not be good by accident.

---

## 19. Security and operational notes

- keep credentials in environment variables
- do not hardcode secrets
- obey reasonable fetch intervals
- do not aggressively crawl sites unnecessarily
- keep the system efficient by preferring feed and index discovery before browser automation

---

## 20. Recommended build phases

## Phase 0 — Project setup
- initialize uv project
- set up base package layout
- add Pydantic models and settings
- set up logging and CLI
- choose SQLite for v1

## Phase 1 — Source dossiers
- create dossier template
- document all chosen sources
- classify each by feed/index/custom strategy
- mark risky sources

## Phase 2 — Minimal ingestion slice
- implement 3 sources first
- run end-to-end from discovery to digest
- test archive and delivery

## Phase 3 — Expand to full curated list
- add remaining sources incrementally
- harden parser tests
- tune relevance and summary prompts

## Phase 4 — Quality hardening
- improve ranking
- improve wrap-up synthesis
- add backfill and rerun commands

---

## 21. Suggested first three pilot sources

To reduce risk, start with three different source types:
- one AI lab source
- one framework source
- one practitioner source

Example pilot set:
- OpenAI
- LangChain
- Simon Willison

This gives variety while keeping the first end-to-end implementation manageable.

---

## 22. Why this architecture fits the product

This architecture is appropriate because the product is a private daily summary bot, not a generalized autonomous web agent. The right system is a reliable content pipeline with typed contracts, isolated source adapters, strong archive behavior, and lightweight delivery.

The first real implementation win is not a fancy UI. It is one dependable daily digest that the user actually trusts.

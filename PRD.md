# PRD.md

# Agentic AI Daily Digest

## 1. Overview

### Product name
Agentic AI Daily Digest

### Product type
Personal daily summary bot for agentic AI content.

### Product vision
A private, high-signal briefing tool that monitors a curated set of top agentic AI sources, detects new posts, summarizes them clearly, and delivers one dependable daily digest with a short end-of-report wrap-up.

### Product thesis
The value is not collecting every article. The value is reducing attention overhead and helping one builder stay current without manually checking dozens of sources every day.

---

## 2. Problem

The agentic AI ecosystem moves too fast to monitor manually. Important posts are spread across AI lab blogs, framework blogs, coding-agent company blogs, and independent practitioner sites. Checking each source every day is repetitive, slow, and mentally expensive.

The user wants:
- one place to receive the important updates
- concise summaries instead of raw links alone
- a short daily synthesis that helps with learning and prioritization
- a private tool, optimized for personal use rather than team workflows or a public SaaS

---

## 3. Target user

### Primary user
A solo builder and learner who wants to stay current on agentic AI and learn from the best sources without doing manual daily scanning.

### User profile
- technically curious
- follows AI tools, labs, and frameworks
- values signal over volume
- wants practical summaries, not generic hype
- prefers a passive daily digest over constant notifications

---

## 4. Core job to be done

> Help me stay on top of agentic AI by automatically collecting the latest relevant posts from a carefully curated list of trusted sources, summarizing them, and giving me one useful digest every day.

---

## 5. Goals

### Primary goals
- Eliminate the need for manual checking of many agentic AI blogs.
- Deliver a reliable daily digest that is fast to scan.
- Surface only relevant posts from the chosen source list.
- Add enough summary and synthesis to support learning.

### Secondary goals
- Build a clean, extensible foundation for adding more sources later.
- Create a reusable content archive for search, retrospective review, and future weekly reports.

### Non-goals for v1
- Public SaaS product
- multi-user accounts
- recommendation engine based on many user profiles
- real-time alerting for every post
- full frontend dashboard before the digest quality is proven
- generalized web-scale news crawler
- complicated multi-agent orchestration

---

## 6. Scope

### In scope for v1
- curated source list of approximately 20-21 sources
- daily scheduled collection
- source ingestion using this priority order:
  1. RSS/feed if available
  2. structured blog index page
  3. custom parser only when justified
- post deduplication
- relevance filtering for agentic AI topics
- structured summaries for new relevant posts
- one daily digest output
- one short daily wrap-up at the end of the digest
- delivery by email and/or Discord webhook
- persistence of source, post metadata, extracted content, summaries, and delivery logs

### Out of scope for v1
- browser UI for browsing all archived posts
- user-configurable preferences UI
- collaborative annotation
- full-text semantic search interface
- mobile app
- monetization

---

## 7. Curated source list for v1

## AI labs
1. Anthropic
2. OpenAI
3. Google DeepMind
4. Meta AI
5. Cohere

## Framework blogs
6. Hugging Face
7. LangChain
8. LlamaIndex
9. Microsoft AutoGen / Agent Framework
10. CrewAI

## Coding-agent blogs
11. GitHub
12. Cursor
13. Replit
14. Cognition Labs / Devin
15. Sourcegraph / Amp

## Practitioner voices
16. Simon Willison
17. Lilian Weng
18. Eugene Yan
19. Jason Liu
20. Sebastian Raschka
21. The Batch / DeepLearning.AI

### Source selection principles
- trusted and high-signal
- publishes meaningful content about agents, coding agents, orchestration, evals, tool use, MCP, or related topics
- not too noisy
- worth maintaining as a source integration

---

## 8. User experience

## Daily experience
The user does nothing. Once per day, the system sends a digest.

### Digest structure
1. Header with date and number of new relevant posts
2. Top items section
3. Per-post summaries
4. End-of-report wrap-up with key insights
5. Optional links to source posts

### Per-post summary structure
- title
- source
- published date
- category
- short summary
- why it matters
- tags
- link

### End-of-report wrap-up structure
A compact synthesis such as:
- major themes today
- repeated trends across sources
- notable disagreement or contrast
- what is most worth reading in full
- what seems incremental vs genuinely important

---

## 9. Functional requirements

## Source management
- The system must maintain a registry of approved sources.
- Each source must store:
  - name
  - category
  - base URL
  - preferred ingestion method
  - fallback ingestion method
  - parsing notes
  - rate limits or crawl precautions
  - active/inactive status

## Discovery and ingestion
- The system must fetch new content from each source on a schedule.
- It must prefer RSS or feed ingestion where possible.
- It must support structured index-page extraction when feed access is absent or incomplete.
- It must support custom parsers for exceptional sources only.
- It must collect at least:
  - URL
  - title
  - author if available
  - publish date if available
  - raw content or extracted markdown/text
  - source name
  - category

## Post normalization
- The system must normalize post metadata into a common schema.
- It must generate stable content fingerprints to avoid duplicates.
- It must track seen posts across runs.

## Relevance filtering
- The system must determine whether a post is relevant to the digest.
- Relevance should prioritize topics like:
  - agent frameworks
  - coding agents
  - orchestration
  - tool use
  - MCP
  - evals for agentic systems
  - memory and planning
  - agent infrastructure
  - agentic product releases with technical substance
- The system should be able to exclude unrelated company/product posts.

## Summarization
- The system must generate a structured summary for each included post.
- The summary should be concise and useful for learning.
- The system should include a “why it matters” field.
- The system should tag posts using a controlled vocabulary.

## Daily digest generation
- The system must compile all included summaries into one daily digest.
- It must rank entries by importance or usefulness.
- It must append a short wrap-up section at the end.

## Delivery
- The system must support at least one delivery channel in v1.
- Preferred delivery channels:
  - email
  - Discord webhook
- Delivery logs must be persisted.

## Archival
- The system must store past digests and individual summarized posts.
- The archive should allow future expansion into weekly or monthly synthesis.

---

## 10. Quality requirements

### Relevance quality
- Most surfaced posts should feel truly related to agentic AI.
- The digest should avoid obvious fluff, generic model announcements, and off-topic company news.

### Summary quality
Each summary should be:
- accurate
- concise
- non-repetitive
- clear enough to scan quickly
- informative enough that the user can decide whether to click through

### Digest quality
A good digest should:
- be readable in under 10 minutes
- include only meaningful items
- have a useful end-of-report synthesis
- feel dependable enough to reduce manual checking behavior

---

## 11. Success criteria

### v1 success looks like
- runs automatically once per day
- monitors all selected sources with acceptable reliability
- sends a digest without manual intervention on most days
- keeps irrelevant items low
- produces summaries the user trusts
- makes the user check fewer sites manually

### Suggested measurable targets
- at least 90% successful daily runs after stabilization
- fewer than 20% irrelevant surfaced posts
- digest reading time under 10 minutes
- at least 2 to 5 posts per digest that feel worth opening in full on active days

---

## 12. Constraints

### Technical constraints
- use Python as the primary implementation language
- use uv for project and dependency management
- use Pydantic for typed schemas and validation
- use Crawl4AI and/or Playwright for scraping and extraction work
- keep architecture simple and maintainable
- prefer deterministic pipeline stages over agentic complexity

### Product constraints
- private tool for one user
- low maintenance burden
- no unnecessary UI in v1
- keep source onboarding manageable

### Operational constraints
- website structures will vary and may change
- some sites will be easy to parse, others brittle
- scheduler and delivery must be robust even if a subset of sources fails

---

## 13. Risks

- Source HTML structures change and break extraction.
- Some sources publish with weak metadata.
- Relevance filtering may include noise or miss important posts.
- Summaries can become repetitive if prompts are weak.
- Too many sources too early can increase maintenance.

### Risk mitigation
- ingest via RSS first whenever possible
- store per-source extraction notes
- isolate source adapters
- add tests for parsers and normalization
- keep custom parsers to a minimum
- review digest outputs regularly during early iterations

---

## 14. Product principles

- Signal over completeness
- Maintainability over cleverness
- One strong daily digest over many noisy notifications
- Typed, testable pipeline over loosely structured scripts
- Private utility first, extensibility second

---

## 15. Release strategy

## v1
- source registry
- ingestion pipeline
- relevance filter
- summarizer
- daily digest compiler
- email and/or Discord delivery
- local archive

## v1.1
- weekly digest
- better ranking
- better tagging
- manual review mode for uncertain posts

## v1.2
- local search over archive
- lightweight UI or terminal report tools
- topic trend tracking over time

---

## 16. First implementation milestone

Before building the full pipeline, the first major milestone is:

### Source integration dossiers
Create one document per source describing:
- official source name
- category
- base URLs
- feed availability
- structured index pages
- likely article URL patterns
- extraction approach
- metadata fields available
- anti-fragility notes
- fallback strategy
- sample selectors or patterns

This reduces future scraping chaos and makes source onboarding deliberate and reproducible.

---

## 17. Open decisions

These can be decided during implementation:
- email only, Discord only, or both for the first deliverable
- SQLite vs Postgres for local persistence in v1
- whether to summarize full article content or excerpted content for each source
- whether to include optional “read this first” ranking labels

---

## 18. Final product statement

Agentic AI Daily Digest is a private personal intelligence tool that monitors a curated set of top agentic AI sources, filters for relevant new posts, summarizes them, and delivers one high-signal daily digest with a short wrap-up that helps the user stay current and learn efficiently.

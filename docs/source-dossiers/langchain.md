# LangChain Source Dossier

## Source name

- Display name: LangChain
- Category: Framework

## URLs

- Base URL: `https://www.langchain.com`
- Blog index URL: `https://blog.langchain.com/`
- Feed URL: `https://blog.langchain.com/rss/`

## Ingestion strategy

- Preferred ingestion method: `feed`
- Fallback ingestion method: `index`

## Discovery and extraction contract

- Article URL patterns:
  - `https://blog.langchain.com/<slug>/`
  - Paginated discovery pages: `https://blog.langchain.com/page/<n>/`
- Metadata extraction strategy:
  - Prefer the RSS feed for title, canonical URL, publish date, and summary data.
  - Fallback discovery should collect root-level post links and ignore `/tag/`, portal, and pagination links that are not articles.
- Content extraction strategy:
  - Extract the main Ghost article body.
  - Strip subscription UI, repeated featured-post sections, and related-story blocks.

## Operational notes

- Dynamic rendering / anti-bot notes:
  - The site is server-rendered on Ghost and exposes an alternate RSS link in the HTML head.
  - The homepage uses a "Load More" affordance, but archive pages remain addressable through `/page/<n>/`.
- Parsing caveats:
  - The index repeats featured content and includes tag links, so dedupe by canonical article URL.
  - Product posts and customer stories may need downstream relevance filtering.
- Rate-limit or crawl notes:
  - Feed-first should cover most changes; only page through archive URLs when the feed is incomplete.

## Verification

- Last verified date: `2026-03-14`
- Implementation status: `adapter_ready`

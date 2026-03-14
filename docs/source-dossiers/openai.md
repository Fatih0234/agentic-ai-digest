# OpenAI Source Dossier

## Source name

- Display name: OpenAI
- Category: AI lab

## URLs

- Base URL: `https://openai.com`
- Blog index URL: `https://openai.com/news/`
- Feed URL: `https://openai.com/news/rss.xml`

## Ingestion strategy

- Preferred ingestion method: `feed`
- Fallback ingestion method: `index`

## Discovery and extraction contract

- Article URL patterns:
  - `https://openai.com/index/*/`
  - `https://openai.com/blog/*/`
  - `https://openai.com/global-affairs/*/`
- Metadata extraction strategy:
  - Prefer the RSS feed for title, canonical link, and published timestamp.
  - When article fetching is added, capture canonical URL, title, published date, and author/byline if present.
- Content extraction strategy:
  - Extract the main article body and ignore header navigation, share controls, and related-link rails.
  - Preserve section labels or update notes when the article contains both an original publish date and later edits.

## Operational notes

- Dynamic rendering / anti-bot notes:
  - The News index is fronted by Cloudflare and may challenge non-browser requests.
  - Prefer feed-first discovery to minimize brittle index scraping.
- Parsing caveats:
  - OpenAI routes content across multiple channel paths; do not assume every post lives under a single slug prefix.
  - The source publishes mixed content, so relevance filtering will need to exclude non-agentic company updates later.
- Rate-limit or crawl notes:
  - Use feed polling as the default path and avoid aggressive retries against challenged pages.

## Verification

- Last verified date: `2026-03-14`
- Implementation status: `adapter_ready`

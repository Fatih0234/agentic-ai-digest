# Simon Willison Source Dossier

## Source name

- Display name: Simon Willison
- Category: Practitioner

## URLs

- Base URL: `https://simonwillison.net`
- Blog index URL: `https://simonwillison.net/entries/`
- Feed URL: `https://simonwillison.net/atom/entries/`

## Ingestion strategy

- Preferred ingestion method: `feed`
- Fallback ingestion method: `index`

## Discovery and extraction contract

- Article URL patterns:
  - `https://simonwillison.net/<year>/<mon>/<day>/<slug>/`
  - Longer-form entries are listed separately from notes, blogmarks, and quotations.
- Metadata extraction strategy:
  - Use the `atom/entries` feed for long-form posts only.
  - Fallback discovery should scan `/entries/` and ignore homepage streams for notes, quotations, and bookmarks.
- Content extraction strategy:
  - Extract the article body plus outbound links and tags when helpful.
  - Strip site chrome and keep the canonical dated permalink as the normalized URL.

## Operational notes

- Dynamic rendering / anti-bot notes:
  - The site is static/server-rendered and friendly to lightweight fetching.
  - The About page documents separate Atom feeds for all activity versus longer-form blog entries.
- Parsing caveats:
  - The homepage mixes multiple content types, so using the dedicated entries feed avoids noise.
  - Tag pages are rich and useful for later enrichment, but they should not drive discovery in phase 2.
- Rate-limit or crawl notes:
  - Standard feed polling plus occasional index fetches should be sufficient.

## Verification

- Last verified date: `2026-03-14`
- Implementation status: `adapter_ready`

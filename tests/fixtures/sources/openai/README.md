# OpenAI Fixture Slot

When the OpenAI adapter is implemented, store representative fixtures here:

- `feed.xml` for the `news/rss.xml` payload
- `article.html` for at least one article page

Parser tests should prove title, canonical URL, publish date, and main-body extraction against saved fixtures instead of live pages.

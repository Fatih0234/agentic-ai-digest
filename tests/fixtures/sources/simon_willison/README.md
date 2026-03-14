# Simon Willison Fixture Slot

When the Simon Willison adapter is implemented, store representative fixtures here:

- `feed.xml` for the `atom/entries` feed
- `entries.html` for the `/entries/` fallback page
- `article.html` for one dated permalink

Parser tests should prove the adapter stays on long-form entries and ignores notes, blogmarks, and other homepage content types.

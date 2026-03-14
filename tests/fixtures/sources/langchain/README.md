# LangChain Fixture Slot

When the LangChain adapter is implemented, store representative fixtures here:

- `feed.xml` for the Ghost RSS feed
- `index.html` for the homepage or paginated archive fallback
- `article.html` for one canonical post page

Parser tests should prove discovery ignores tag and portal links and that article extraction returns the expected title, URL, and publish date.

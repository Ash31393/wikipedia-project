# Wikipedia API Explorer

## Project goal

Use your existing Python repository to learn how to turn Wikipedia API responses into useful data. Start with a small command-line explorer. You can decide later whether it becomes a research tool, a revision-history tracker, or a data pipeline.

## First assignment for the coding agent

Read the active repository instructions and reuse the existing package, CLI, and HTTP client where practical. Use the repository's package and command names. The examples below use `wiki-explorer` as a working name.

```sh
uv sync
uv run wiki-explorer search "Boston and Maine Railroad" --limit 5
uv run wiki-explorer page "Boston and Maine Railroad"
```

1. **Search by keyword.** Send a GET to `https://en.wikipedia.org/w/api.php` with `action=query`, `list=search`, `srsearch=<query>`, `srnamespace=0`, `srlimit=<limit>`, `format=json`, and `formatversion=2`. Read `query.search` and print titles and page IDs. For the first pass, use a single request and limit results to 1–20.
2. **Look up one article.** Use the same endpoint with `action=query`, `titles=<title>`, `redirects=1`, `prop=info|revisions`, `inprop=url`, `rvprop=ids|timestamp`, `rvlimit=1`, `format=json`, and `formatversion=2`. Read `query.pages` and show the resolved article title, page ID, URL, and latest revision timestamp in UTC. If the API supplies no revision metadata, show it as unavailable. Report missing pages clearly.
3. **Make requests predictable.** Pass query parameters through the HTTP client so it handles encoding. Configure a descriptive User-Agent with a real project contact, such as a public repo URL, and set a timeout. These public read calls need no API key. Handle HTTP failures, timeouts, invalid JSON, and top-level MediaWiki errors, including errors returned with HTTP 200. For rate limiting, surface a clear message with any Retry-After hint and avoid immediate retries.
4. **Verify and explain.** Use offline HTTP fixtures for a successful search, empty results, redirect resolution, a missing page, and a representative failed request. Run the repository's normal checks and, if network access permits, both README examples. Explain how each command's parameters map to the JSON fields it uses.

## Definition of done

A fresh checkout can install from `pyproject.toml` using the documented package workflow. A learner can search, pick a result, and inspect its source URL and latest edit timestamp. The README includes setup, both commands, and one annotated example response. Automated checks run without hitting Wikipedia.

## Optional next milestones

| Milestone | Source | Output |
|---|---|---|
| 2. Explore article history | Action API revisions module | Export revision IDs and timestamps to CSV. Pass the response's full continuation object into each subsequent request. |
| 3. Compare public interest | Wikimedia Pageviews API | Compare daily views for articles such as Haverhill, Lowell, and Lawrence. Label date range, access type, and agent filters. |
| 4. Save repeatable snapshots | SQLite plus API results | Store page metadata and revision snapshots. Key by wiki and page or revision ID. Add a small cache to reduce repeat requests. |
| 5. Explore related topics | Action API links and categories, or Wikidata | Pick one question, such as how New England railroad articles connect, and show links or structured entity fields. |

Keep milestone 1 to English Wikipedia and GET requests. Save databases, dashboards, and scheduled fetches for a later assignment.

## Documentation

- [MediaWiki search](https://www.mediawiki.org/wiki/API:Search)
- [Page information](https://www.mediawiki.org/wiki/API:Info)
- [Revisions](https://www.mediawiki.org/wiki/API:Revisions)
- [API etiquette and User-Agent guidance](https://www.mediawiki.org/wiki/API:Etiquette)
- [Wikimedia Pageviews API](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/reference/page-views.html)

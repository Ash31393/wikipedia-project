# Wikipedia API Explorer (`wiki-explorer`)

A learning-first Python project for exploring English Wikipedia with the [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Main_page), structured with the [Agent-template](https://github.com/Ash31393/Agent-template) workflow.

## Setup (`uv` + `pyproject.toml`)

```sh
uv sync
uv run pytest
uv run wiki-explorer --help
```

## Milestone 1 Commands (Target)

Once we complete Milestone 1 in `WIKIPEDIA_API_PROJECT_BRIEF.md`, the CLI will support:

```sh
uv run wiki-explorer search "Boston and Maine Railroad" --limit 5
uv run wiki-explorer page "Boston and Maine Railroad"
```

### How MediaWiki Action API Parameters Map to JSON Fields

1. **Keyword search (`list=search`)**:
   - Request query parameters: `action=query`, `list=search`, `srsearch=<query>`, `srnamespace=0`, `srlimit=<limit>`, `format=json`, `formatversion=2`.
   - Response JSON path: `query.search[]` -> each item provides `title` (article title) and `pageid` (unique integer page ID).
2. **Single article lookup (`prop=info|revisions`)**:
   - Request query parameters: `action=query`, `titles=<title>`, `redirects=1`, `prop=info|revisions`, `inprop=url`, `rvprop=ids|timestamp`, `rvlimit=1`, `format=json`, `formatversion=2`.
   - Response JSON path:
     - `query.redirects[]`: optional redirect resolution mapping (`from` -> `to`).
     - `query.pages[0]`: contains `title`, `pageid`, `fullurl` (from `inprop=url`), `missing` (boolean when not found), and `revisions[0]` with `revid` and `timestamp` (UTC ISO-8601 from `rvprop=ids|timestamp`).

### Example Annotated MediaWiki Response (`formatversion=2`)

```json
{
  "batchcomplete": true,
  "query": {
    "redirects": [
      { "from": "B&M Railroad", "to": "Boston and Maine Railroad" }
    ],
    "pages": [
      {
        "pageid": 491620,
        "ns": 0,
        "title": "Boston and Maine Railroad",
        "fullurl": "https://en.wikipedia.org/wiki/Boston_and_Maine_Railroad",
        "revisions": [
          {
            "revid": 1259843210,
            "parentid": 1259001122,
            "timestamp": "2026-01-15T18:42:11Z"
          }
        ]
      }
    ]
  }
}
```

## Project Layout

- `src/wiki_explorer/`: Package source (`api.py` for the MediaWiki client, `cli.py` for the `wiki-explorer` CLI, `backend/` for the preserved FastAPI + SQLAlchemy US states backend).
- `tests/`: Automated offline unit tests (`test_wiki_explorer.py`, `test_backend_app.py`).
- `agent-workflow/` & `.cursor/`: Learning-first agent workflow settings, handoff tracking, and specialist subagents imported from `vendor/agent-template`.
- `archive/legacy-setup/`: Archived pre-migration setup files (`backend/requirements.txt`, `intro.txt`) and `INDEX.md`.

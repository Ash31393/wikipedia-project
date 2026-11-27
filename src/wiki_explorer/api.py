"""MediaWiki Action API client for English Wikipedia (Milestone 1).

Guided learning file: we will build `WikipediaClient` here step by step.
"""

from __future__ import annotations

DEFAULT_API_URL = "https://en.wikipedia.org/w/api.php"
DEFAULT_USER_AGENT = (
    "wiki-explorer/0.1.0 (https://github.com/Ash31393/wikipedia-project; "
    "learning-project) httpx"
)
DEFAULT_TIMEOUT_SECONDS = 10.0

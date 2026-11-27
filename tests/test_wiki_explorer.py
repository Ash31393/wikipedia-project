"""Offline unit tests for Wikipedia API Explorer (`wiki-explorer`).

We will add offline `httpx.MockTransport` tests here as we implement Milestone 1.
"""

from __future__ import annotations

from wiki_explorer.cli import run_cli


def test_cli_smoke(capsys) -> None:
    exit_code = run_cli([])
    assert exit_code == 0
    captured = capsys.readouterr()
    assert "wiki-explorer is installed and ready" in captured.out

"""Command-line interface for Wikipedia API Explorer (`wiki-explorer`).

Guided learning file: we will wire `search` and `page` subcommands here.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="wiki-explorer",
        description="Explore English Wikipedia via the MediaWiki Action API.",
    )
    return parser


def run_cli(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    parser.parse_args(argv)
    print("wiki-explorer is installed and ready for Milestone 1!")
    return 0


def main() -> None:
    raise SystemExit(run_cli())


if __name__ == "__main__":
    main()

"""Compatibility re-export for `backend` package."""

from wiki_explorer.backend import (
    Base,
    City,
    SessionLocal,
    State,
    StateCreate,
    app,
    engine,
    get_db,
)

__all__ = [
    "Base",
    "City",
    "SessionLocal",
    "State",
    "StateCreate",
    "app",
    "engine",
    "get_db",
]

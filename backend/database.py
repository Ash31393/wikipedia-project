"""Compatibility re-export for `backend.database`."""

from wiki_explorer.backend.database import (
    SQLALCHEMY_DATABASE_URL,
    SessionLocal,
    engine,
    get_db,
)

__all__ = ["SQLALCHEMY_DATABASE_URL", "SessionLocal", "engine", "get_db"]

"""Compatibility re-export for `backend.app`."""

from wiki_explorer.backend.app import (
    StateCreate,
    app,
    create_state,
    init_db,
    read_state,
    read_state_by_abbreviation,
    read_state_by_name,
    search_states,
)

__all__ = [
    "StateCreate",
    "app",
    "create_state",
    "init_db",
    "read_state",
    "read_state_by_abbreviation",
    "read_state_by_name",
    "search_states",
]

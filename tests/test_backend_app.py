"""Unit tests for the preserved US States FastAPI + SQLAlchemy backend."""

from __future__ import annotations

from collections.abc import Generator

import pytest
from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from backend.app import (
    StateCreate,
    create_state,
    read_state,
    read_state_by_abbreviation,
    read_state_by_name,
    search_states,
)
from backend.models import Base


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(bind=engine)
    testing_session_local = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
    )
    session = testing_session_local()
    try:
        yield session
    finally:
        session.close()


def test_create_and_query_states(db_session: Session) -> None:
    created = create_state(
        StateCreate(name="Massachusetts", abbreviation="MA"),
        db=db_session,
    )
    assert created.id is not None
    assert created.name == "Massachusetts"
    assert created.abbreviation == "MA"

    by_id = read_state(created.id, db=db_session)
    assert by_id == {"id": created.id, "name": "Massachusetts", "abbreviation": "MA"}

    by_abbr = read_state_by_abbreviation("ma", db=db_session)
    assert by_abbr["name"] == "Massachusetts"

    by_name = read_state_by_name("massachusetts", db=db_session)
    assert by_name["abbreviation"] == "MA"

    matches = search_states("Mass", db=db_session)
    assert len(matches) == 1
    assert matches[0]["abbreviation"] == "MA"


def test_duplicate_state_rejected(db_session: Session) -> None:
    create_state(StateCreate(name="Maine", abbreviation="ME"), db=db_session)
    with pytest.raises(HTTPException) as exc_info:
        create_state(StateCreate(name="Maine", abbreviation="ME"), db=db_session)
    assert exc_info.value.status_code == 400

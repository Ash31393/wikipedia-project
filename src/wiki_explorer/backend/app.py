"""FastAPI application for US states lookup and creation."""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from wiki_explorer.backend.database import engine, get_db
from wiki_explorer.backend.models import Base, State

app = FastAPI(title="Wikipedia US States API")

DbSession = Annotated[Session, Depends(get_db)]


class StateCreate(BaseModel):
    name: str
    abbreviation: str


def init_db() -> None:
    """Create database tables if they do not exist."""
    Base.metadata.create_all(bind=engine)


@app.get("/states/{state_id}")
def read_state(state_id: int, db: DbSession) -> dict[str, int | str]:
    state = db.query(State).filter(State.id == state_id).first()
    if state is None:
        raise HTTPException(status_code=404, detail="State not found")
    return {"id": state.id, "name": state.name, "abbreviation": state.abbreviation}


@app.get("/states/abbreviation/{abbr}")
def read_state_by_abbreviation(abbr: str, db: DbSession) -> dict[str, int | str]:
    state = db.query(State).filter(State.abbreviation == abbr.upper()).first()
    if state is None:
        raise HTTPException(status_code=404, detail="State not found")
    return {"id": state.id, "name": state.name, "abbreviation": state.abbreviation}


@app.get("/states/name/{state_name}")
def read_state_by_name(state_name: str, db: DbSession) -> dict[str, int | str]:
    state = db.query(State).filter(State.name.ilike(state_name)).first()
    if state is None:
        raise HTTPException(status_code=404, detail="State not found")
    return {"id": state.id, "name": state.name, "abbreviation": state.abbreviation}


@app.get("/states/search/")
def search_states(query: str, db: DbSession) -> list[dict[str, int | str]]:
    states = db.query(State).filter(State.name.ilike(f"%{query}%")).all()
    return [
        {"id": s.id, "name": s.name, "abbreviation": s.abbreviation}
        for s in states
    ]


@app.post("/states/", response_model=None)
def create_state(state: StateCreate, db: DbSession) -> State:
    existing = (
        db.query(State)
        .filter((State.name == state.name) | (State.abbreviation == state.abbreviation))
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="State already exists")
    db_state = State(name=state.name, abbreviation=state.abbreviation)
    db.add(db_state)
    db.commit()
    db.refresh(db_state)
    return db_state

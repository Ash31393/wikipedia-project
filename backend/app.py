from typing import List
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from models import Base, State
from database import engine, get_db
from fastapi import Path

app = FastAPI()


class StateCreate(BaseModel):
    name: str
    abbreviation: str


# Create the database tables
Base.metadata.create_all(bind=engine)


@app.get("/states/{state_id}")
def read_state(state_id: int, db: Session = Depends(get_db)):
    state = db.query(State).filter(State.id == state_id).first()
    if state is None:
        raise HTTPException(status_code=404, detail="State not found")
    return {"id": state.id, "name": state.name, "abbreviation": state.abbreviation}


@app.get("/states/abbreviation/{abbr}")
def read_state_by_abbreviation(abbr: str, db: Session = Depends(get_db)):
    state = db.query(State).filter(State.abbreviation == abbr.upper()).first()
    if state is None:
        raise HTTPException(status_code=404, detail="State not found")
    return {"id": state.id, "name": state.name, "abbreviation": state.abbreviation}


@app.get("/states/name/{state_name}")
def read_state_by_name(state_name: str, db: Session = Depends(get_db)):
    state = db.query(State).filter(State.name.ilike(state_name)).first()
    if state is None:
        raise HTTPException(status_code=404, detail="State not found")
    return {"id": state.id, "name": state.name, "abbreviation": state.abbreviation}


@app.get("/states/search/")
def search_states(query: str, db: Session = Depends(get_db)):
    states = db.query(State).filter(State.name.ilike(f"%{query}%")).all()
    return [
        {"id": s.id, "name": s.name, "abbreviation": s.abbreviation}
        for s in states
    ]


@app.post("/states/")
def create_state(state: StateCreate, db: Session = Depends(get_db)):
    # Check if state already exists
    existing = db.query(State).filter(
        (State.name == state.name) | (State.abbreviation == state.abbreviation)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="State already exists")
    db_state = State(name=state.name, abbreviation=state.abbreviation)
    db.add(db_state)
    db.commit()
    db.refresh(db_state)
    return db_state

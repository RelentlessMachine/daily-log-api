import datetime
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

import db


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    yield


app = FastAPI(lifespan=lifespan)


class Entry(BaseModel):
    date: datetime.date
    steps: int = Field(ge=0)
    sleep_hours: float = Field(ge=0, le=24)
    study_minutes: int = Field(ge=0)


@app.get("/")
def read_root():
    return {"message": "hello"}


@app.post("/entries")
def add_entry(entry: Entry):
    db.add_entry(entry.date.isoformat(), entry.steps, entry.sleep_hours, entry.study_minutes)
    return entry


@app.get("/entries")
def list_entries():
    return db.list_entries()


@app.get("/entries/{entry_date}")
def get_entry(entry_date: datetime.date):
    entry = db.get_entry(entry_date.isoformat())
    if entry is None:
        raise HTTPException(status_code=404, detail="entry not found")
    return entry


@app.get("/stats")
def stats():
    return db.get_stats()

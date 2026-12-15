from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel

import db


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    yield


app = FastAPI(lifespan=lifespan)


class Entry(BaseModel):
    date: str
    steps: int
    sleep_hours: float
    study_minutes: int


@app.get("/")
def read_root():
    return {"message": "hello"}


@app.post("/entries")
def add_entry(entry: Entry):
    db.add_entry(entry.date, entry.steps, entry.sleep_hours, entry.study_minutes)
    return entry


@app.get("/entries")
def list_entries():
    return db.list_entries()

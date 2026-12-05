from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

entries = []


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
    entries.append(entry)
    return entry


@app.get("/entries")
def list_entries():
    return entries

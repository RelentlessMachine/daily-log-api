import json
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

DATA_FILE = Path("entries.json")

class Entry(BaseModel):
    date: str
    steps: int
    sleep_hours: float
    study_minutes: int

def load_entries() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text())


def save_entries(entries: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(entries, indent=2))

@app.get("/")
def read_root():
    return {"message": "hello"}

@app.post("/entries")
def add_entry(entry: Entry):
    entries = load_entries()
    entries.append(entry.model_dump())
    save_entries(entries)
    return entry

@app.get("/entries")
def list_entries():
    return load_entries()

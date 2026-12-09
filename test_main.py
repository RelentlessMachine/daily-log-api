import json

import pytest
from fastapi.testclient import TestClient

import main
from main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def temp_data_file(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DATA_FILE", tmp_path / "entries.json")


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "hello"}


def test_add_entry():
    response = client.post(
        "/entries",
        json={"date": "2026-12-06", "steps": 21500, "sleep_hours": 8.1, "study_minutes": 60},
    )
    assert response.status_code == 200
    assert response.json()["steps"] == 21500


def test_list_entries():
    client.post(
        "/entries",
        json={"date": "2026-12-07", "steps": 1000, "sleep_hours": 7.0, "study_minutes": 30},
    )
    response = client.get("/entries")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["date"] == "2026-12-07"


def test_entry_is_saved_to_file():
    client.post(
        "/entries",
        json={"date": "2026-12-08", "steps": 11500, "sleep_hours": 8.0, "study_minutes": 20},
    )
    saved = json.loads(main.DATA_FILE.read_text())
    assert saved[0]["date"] == "2026-12-08"

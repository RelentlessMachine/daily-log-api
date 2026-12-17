import pytest
from fastapi.testclient import TestClient

import db
from main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_FILE", str(tmp_path / "test.db"))
    db.init_db()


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


def test_entry_is_saved_to_db():
    client.post(
        "/entries",
        json={"date": "2026-12-08", "steps": 11500, "sleep_hours": 8.0, "study_minutes": 20},
    )
    saved = db.list_entries()
    assert saved[0]["date"] == "2026-12-08"


def test_bad_date_is_rejected():
    response = client.post(
        "/entries",
        json={"date": "banana", "steps": 1000, 
        "sleep_hours": 7.0, "study_minutes": 10},
    )
    assert response.status_code == 422


def test_negative_steps_is_rejected():
    response = client.post(
        "/entries",
        json={"date": "2026-12-16", "steps": -5, 
        "sleep_hours": 7.0, "study_minutes": 10},
    )
    assert response.status_code == 422

def test_rejected_entry_is_not_saved():
    client.post(
        "/entries",
        json={"date": "banana", "steps": 1000,
        "sleep_hours": 7.0, "study_minutes": 10
        }
    )
    assert db.list_entries() == []



def test_get_entry_by_date():
    client.post(
        "/entries",
        json={"date": "2026-12-17", "steps": 5000, 
        "sleep_hours": 7.0, "study_minutes": 15},
        )
    response = client.get("/entries/2026-12-17")
    assert response.status_code == 200
    assert response.json()["steps"] == 5000

def test_get_missing_entry_returns_404():
    response = client.get("/entries/2026-01-01")
    assert response.status_code == 404

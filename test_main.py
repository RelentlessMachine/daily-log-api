from fastapi.testclient import TestClient
from main import app


client = TestClient(app)

client.get('/')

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
    assert response.json()[-1]["date"] == "2026-12-07"

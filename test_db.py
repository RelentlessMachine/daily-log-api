import pytest

import db

@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_FILE", str(tmp_path / "test.db"))
    db.init_db()


def test_list_is_empty_at_start():
    assert db.list_entries() == []


def test_add_and_list_entry():
    db.add_entry("2026-12-11", 9000, 6.5, 30)
    entries = db.list_entries()
    assert len(entries) == 1
    assert entries[0] == {
        "date": "2026-12-11",
        "steps": 9000,
        "sleep_hours": 6.5,
        "study_minutes": 30
     }


def test_get_entry_returns_none_when_missing():
    assert db.get_entry("2026-01-01") is None

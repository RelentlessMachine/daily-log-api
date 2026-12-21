import sqlite3

DB_FILE = "entries.db"

def get_connection():
    return sqlite3.connect(DB_FILE)


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            steps INTEGER NOT NULL,
            sleep_hours REAL NOT NULL,
            study_minutes INTEGER NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def add_entry(date, steps, sleep_hours, study_minutes):
    conn = get_connection()
    conn.execute(
        "INSERT INTO entries (date, steps, sleep_hours, study_minutes) VALUES (?, ?, ?, ?)",
        (date, steps, sleep_hours, study_minutes),
    )
    conn.commit()
    conn.close()


def list_entries():
    conn = get_connection()
    rows = conn.execute(
        "SELECT date, steps, sleep_hours, study_minutes FROM entries ORDER BY id"
    ).fetchall()
    conn.close()
    return [
        {"date": r[0], "steps": r[1], "sleep_hours": r[2], "study_minutes": r[3]}
        for r in rows
    ]


def get_entry(date):
    conn = get_connection()
    row = conn.execute(
        "SELECT date, steps, sleep_hours, study_minutes FROM entries WHERE date = ? ORDER BY id DESC LIMIT 1",
        (date,),
    ).fetchone()
    conn.close()
    if row is None:
        return None
    return {"date": row[0], "steps": row[1],"sleep_hours": row[2], "study_minutes": row[3]}


def get_stats():
    conn = get_connection()
    row = conn.execute(
        "SELECT COUNT (*), AVG(steps), AVG(sleep_hours),AVG(study_minutes) FROM entries"
        ).fetchone()
    conn.close()
    count, avg_steps, avg_sleep, avg_study = row
    if count == 0:
        return {"count": 0, "avg_steps": None, "avg_sleep": None, "avg_study": None}

    return {
        "count": count,
        "avg_steps": round(avg_steps),
        "avg_sleep_hours": round(avg_sleep, 1),
        "avg_study_minutes": round(avg_study),
    }

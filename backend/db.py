import sqlite3
import threading
import datetime

DB_PATH = "meetings.db"
_lock = threading.Lock()
_conn = sqlite3.connect(DB_PATH, check_same_thread=False)
_conn.row_factory = sqlite3.Row


def init_db():
    with _lock:
        _conn.execute(
            """
            CREATE TABLE IF NOT EXISTS meetings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                transcript TEXT,
                summary TEXT,
                key_decisions TEXT,
                action_items TEXT,
                error TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        _conn.commit()


def _now():
    return datetime.datetime.utcnow().isoformat()


def create_meeting(filename: str) -> int:
    now = _now()
    with _lock:
        cur = _conn.execute(
            "INSERT INTO meetings (filename, status, created_at, updated_at) VALUES (?, 'pending', ?, ?)",
            (filename, now, now),
        )
        _conn.commit()
        return cur.lastrowid


def update_meeting(meeting_id: int, **fields):
    fields["updated_at"] = _now()
    columns = ", ".join(f"{k} = ?" for k in fields)
    values = list(fields.values()) + [meeting_id]
    with _lock:
        _conn.execute(f"UPDATE meetings SET {columns} WHERE id = ?", values)
        _conn.commit()


def get_meeting(meeting_id: int):
    with _lock:
        return _conn.execute("SELECT * FROM meetings WHERE id = ?", (meeting_id,)).fetchone()


def list_meetings():
    with _lock:
        return _conn.execute("SELECT * FROM meetings ORDER BY id DESC").fetchall()

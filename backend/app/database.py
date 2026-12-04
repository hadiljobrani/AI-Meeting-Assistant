import json
import sqlite3

from app.config import DB_PATH

JSON_COLUMNS = ("segments", "participants", "decisions", "tasks")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS meetings (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            title        TEXT NOT NULL,
            date         TEXT NOT NULL,
            language     TEXT NOT NULL,
            audio_path   TEXT,
            transcript   TEXT,
            segments     TEXT,
            summary      TEXT,
            participants TEXT,
            decisions    TEXT,
            tasks        TEXT,
            created_at   TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()


def save_meeting(data):
    conn = get_connection()
    cur = conn.execute(
        """
        INSERT INTO meetings
        (title, date, language, audio_path, transcript, segments,
         summary, participants, decisions, tasks)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data["title"],
            data["date"],
            data["language"],
            data["audio_path"],
            data["transcript"],
            json.dumps(data["segments"], ensure_ascii=False),
            data["summary"],
            json.dumps(data["participants"], ensure_ascii=False),
            json.dumps(data["decisions"], ensure_ascii=False),
            json.dumps(data["tasks"], ensure_ascii=False),
        ),
    )
    conn.commit()
    meeting_id = cur.lastrowid
    conn.close()
    return meeting_id


def _to_dict(row):
    meeting = dict(row)
    for col in JSON_COLUMNS:
        meeting[col] = json.loads(meeting[col]) if meeting[col] else []
    return meeting


def get_meeting(meeting_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM meetings WHERE id = ?", (meeting_id,)
    ).fetchone()
    conn.close()
    return _to_dict(row) if row else None


def list_meetings():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM meetings ORDER BY id DESC").fetchall()
    conn.close()
    return [_to_dict(r) for r in rows]
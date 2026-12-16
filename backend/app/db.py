"""SQLite storage for draws, using Python's built-in sqlite3."""

import os
import secrets
import sqlite3


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(os.environ.get("SANTA_DB", "santa.db"), check_same_thread=False)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS matches ("
        "draw_id TEXT, name TEXT, code TEXT, gives_to TEXT, PRIMARY KEY (draw_id, code))"
    )
    return conn


def save_draw(conn: sqlite3.Connection, pairs: dict[str, str]) -> tuple[str, dict[str, str]]:
    draw_id = secrets.token_urlsafe(8)
    codes = {name: secrets.token_urlsafe(8) for name in pairs}
    with conn:
        conn.executemany(
            "INSERT INTO matches VALUES (?, ?, ?, ?)",
            [(draw_id, name, codes[name], gives_to) for name, gives_to in pairs.items()],
        )
    return draw_id, codes


def find_match(conn: sqlite3.Connection, draw_id: str, code: str) -> tuple[str, str] | None:
    row = conn.execute(
        "SELECT name, gives_to FROM matches WHERE draw_id = ? AND code = ?", (draw_id, code)
    ).fetchone()
    return (row[0], row[1]) if row else None

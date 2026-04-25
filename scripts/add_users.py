#!/usr/bin/env python3
"""Create a users table and insert seed users into a SQLite database."""

from __future__ import annotations

import sqlite3
from pathlib import Path

DB_PATH = Path("db/app.db")

USERS = [
    ("alice", "alice@example.com", "admin"),
    ("bob", "bob@example.com", "editor"),
    ("carol", "carol@example.com", "viewer"),
]


def main() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                role TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.executemany(
            """
            INSERT INTO users (username, email, role)
            VALUES (?, ?, ?)
            ON CONFLICT(username) DO UPDATE SET
                email = excluded.email,
                role = excluded.role
            """,
            USERS,
        )
        conn.commit()

    print(f"Added/updated {len(USERS)} users in {DB_PATH}")


if __name__ == "__main__":
    main()

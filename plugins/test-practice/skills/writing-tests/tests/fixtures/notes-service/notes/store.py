"""SQLite storage for notes."""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Note:
    id: int | None
    title: str
    body: str
    tags: list[str] = field(default_factory=list)
    created: float = 0.0


class NoteStore:
    """Stores notes in an SQLite file."""

    def __init__(self, path: Path) -> None:
        self._db = sqlite3.connect(path, check_same_thread=False)
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT,"
            " body TEXT, tags TEXT, created REAL)"
        )

    def add(self, note: Note) -> Note:
        cur = self._db.execute(
            "INSERT INTO notes (title, body, tags, created) VALUES (?, ?, ?, ?)",
            (note.title, note.body, json.dumps(note.tags), note.created),
        )
        self._db.commit()
        note.id = cur.lastrowid
        return note

    def all(self) -> list[Note]:
        rows = self._db.execute("SELECT id, title, body, tags, created FROM notes")
        return [Note(r[0], r[1], r[2], json.loads(r[3]), r[4]) for r in rows]

    def update(self, note: Note) -> None:
        self._db.execute(
            "UPDATE notes SET title=?, body=?, tags=?, created=? WHERE id=?",
            (note.title, note.body, json.dumps(note.tags), note.created, note.id),
        )
        self._db.commit()

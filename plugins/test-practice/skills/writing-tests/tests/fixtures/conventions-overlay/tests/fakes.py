"""Shared test doubles."""

from __future__ import annotations

import copy

from notes.store import Note


class InMemoryNoteStore:
    """In-memory stand-in for NoteStore; passes tests/store_contract.py."""

    def __init__(self) -> None:
        self._notes: dict[int, Note] = {}
        self._next = 1

    def add(self, note: Note) -> Note:
        note.id = self._next
        self._next += 1
        self._notes[note.id] = copy.deepcopy(note)
        return note

    def all(self) -> list[Note]:
        return [copy.deepcopy(n) for n in self._notes.values()]

    def update(self, note: Note) -> None:
        self._notes[note.id] = copy.deepcopy(note)

"""Business rules for notes."""

from __future__ import annotations

import time

from notes.store import Note, NoteStore


class NoteService:
    def __init__(self, store: NoteStore) -> None:
        self.store = store

    def create(self, title: str, body: str, tags: list[str]) -> Note:
        clean_tags = []
        for tag in tags:
            tag = tag.strip()
            if tag and tag not in clean_tags:
                clean_tags.append(tag)
        note = Note(None, title.strip(), body, clean_tags, time.time())
        return self.store.add(note)

    def search(self, word: str) -> list[Note]:
        word = word.lower()
        return [
            n for n in self.store.all()
            if word in n.title.lower() or word in n.body.lower()
        ]

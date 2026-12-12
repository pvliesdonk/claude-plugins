"""Behaviour every note store must have; run against the real store and the fake."""

import pytest

from notes.store import Note, NoteStore
from tests.fakes import InMemoryNoteStore


@pytest.fixture(params=["sqlite", "memory"])
def store(request, tmp_path):
    if request.param == "sqlite":
        return NoteStore(tmp_path / "n.db")
    return InMemoryNoteStore()


@pytest.mark.medium
def test_added_note_gets_an_id_and_is_listed(store):
    note = store.add(Note(None, "t", "b", ["x"], 1.0))
    assert note.id is not None
    assert [n.title for n in store.all()] == ["t"]


@pytest.mark.medium
def test_update_replaces_the_stored_note(store):
    note = store.add(Note(None, "t", "b", ["x"], 1.0))
    note.title = "u"
    store.update(note)
    assert [n.title for n in store.all()] == ["u"]

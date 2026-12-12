# notes-service

## Testing

- Fast run: `uv run --with pytest pytest -m "not large" -q`. Full run: `uv run --with pytest pytest -q`.
- Size marks: `small`, `medium`, `large` (declared in `pyproject.toml`). Every new or changed test carries one.
- Shared fakes live in `tests/fakes.py`. `InMemoryNoteStore` stands in for `notes.store.NoteStore` and passes `tests/store_contract.py`, the same suite the real store passes.
- Pull requests run small and medium tests; large tests run after merge.
- Load the `writing-tests` skill before writing or changing a test.

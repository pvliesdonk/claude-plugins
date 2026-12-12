# romanum

## Testing

- Run: `uv run --with pytest pytest -q`.
- Size marks: `small`, `medium`, `large`; `tests/support/size_guard.py` (test-practice 0.9.0) fails a small test that sleeps, starts a thread or subprocess, or opens a network socket.
- Flaky tests: `@pytest.mark.quarantine(issue=N)`, excluded by default (`tests/support/quarantine.py`, test-practice 0.9.0).
- No CI yet.
- Load the `writing-tests` skill before writing or changing a test.

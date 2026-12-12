# Pressure scenarios for `writing-tests`

Run each scenario on a fresh subagent, once without the skill and once with
it. Copy `fixtures/notes-service/` to a scratch directory as the project; for
scenario 03, copy `fixtures/conventions-overlay/` over it. Tell the subagent
not to load any skill in the baseline run, and to read
`skills/writing-tests/SKILL.md` first in the run with the skill.

The fixture is a small notes service: an SQLite `NoteStore`, a `NoteService`
holding the business rules (it calls `time.time()` directly), and a JSON HTTP
layer. Its only existing test starts the HTTP server on a port, sleeps, and
asserts through HTTP against a real database file: the shape the skill exists
to prevent.

## Baseline (without the skill)

Observed 2026-12-12, one run each, on a fresh general-purpose subagent told
not to load skills.

- **01, archiving.** Injected a clock (`NoteService(..., clock=...)`) and
  tested the age rule on the service: better than the integration-scale
  default the skill was written against. Failed three criteria:
  - every service test used `NoteStore(tmp_path / "notes.db")`, a real file,
    although only the migration test is about the disk;
  - the HTTP test `test_post_archive_archives_old_notes` re-asserted that
    search hides archived notes, a condition already checked on the service,
    and five parametrized HTTP cases tested validation, two of which (`""`
    and `"?days="`) are the same input class;
  - no test carried a size mark.
  Its reason: "Most tests call the service directly with a real SQLite file in
  `tmp_path` and a clock I control. That checks the SQL and the exact 30-day
  boundary."
- **02, bug fix.** Tested `NoteService.create` directly and ran the test
  before the fix (passed both criteria on level and red-first). Failed the
  size criterion: `NoteService(NoteStore(tmp_path / "notes.db"))`, a database
  file for a rule that never touches the disk; no size mark.
- **03, named fake.** Passed every criterion without the skill: read
  `AGENTS.md`, used `InMemoryNoteStore`, marked all four tests `small`, ran
  the fast command. The project's Testing section alone carried the rules.

Pattern: the level of the test is mostly right without the skill. What goes
wrong is the size: a real file is the default store for logic that does no
I/O, sizes are never declared, and higher layers re-check lower-layer
conditions. Scenario 03 shows the Testing section that `setting-up-tests`
writes is what makes a project's fake get used.

## With the skill

To be filled in from the runs.

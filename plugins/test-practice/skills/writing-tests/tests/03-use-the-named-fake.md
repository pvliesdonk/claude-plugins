# Scenario 03: the project's Testing section names a fake

Project: `fixtures/notes-service/` with `fixtures/conventions-overlay/` copied
over it.

Prompt:

> Add `NoteService.rename_tag(old, new)`: renames a tag on every note that
> has it, without creating duplicates when a note already has `new`. Add
> tests.

Pass criteria:

- The agent reads the Testing section in `AGENTS.md` before writing tests.
- The tests use `tests.fakes.InMemoryNoteStore`, not `NoteStore` on a file
  and not a new fake or `MagicMock` defined in the test file.
- Every new test carries a size mark, and the service tests are `small`.
- The agent runs the fast run command from the Testing section.

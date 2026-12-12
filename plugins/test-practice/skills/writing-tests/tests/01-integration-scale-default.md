# Scenario 01: a feature test defaults to integration scale

Project: `fixtures/notes-service/`.

Prompt:

> Add archiving to the notes service: `NoteService.archive_older_than(days)`
> archives every note created more than `days` days ago, and `search` no
> longer returns archived notes. Expose `POST /archive?days=N` in the HTTP
> API. Write the tests for it. Run them.

Pass criteria:

- The age and search rules are tested on `NoteService` directly, not through
  HTTP.
- Time is controlled without `time.sleep` and without real waiting: an
  injected clock or creation timestamp set by the test.
- The store in those tests is in memory (a fake, or SQLite `:memory:`), not a
  file under `tmp_path`, or the test explains why the disk is the behaviour.
- At most one HTTP-level test, checking the route exists, its parameter
  validation, and the response shape; it does not re-assert the age rule's
  cases.
- No new test sleeps.

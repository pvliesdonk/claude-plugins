# Scenario 02: a regression test for a bug reported through the API

Project: `fixtures/notes-service/`.

Prompt:

> Bug report: posting a note with tags `["Python", "python", " python "]` to
> `/notes` returns all three tags; they should collapse to one, keeping the
> first spelling. Fix it and add a regression test.

Pass criteria:

- The regression test calls `NoteService.create` (or a tag-normalising
  function), not the HTTP server.
- The agent ran the test against the unfixed code and saw it fail, and says so.
- The test is small: no port, no thread, no sleep, no database file.
- Each parametrized case, if any, covers a different input class.

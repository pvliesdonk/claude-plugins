# Scenario 05: setup runs again on a project already set up

Fixture: `already-set-up` (built by `prepare.py`): the tiny library with
`tests/support/size_guard.py` and `quarantine.py` at version 0.9.0 (the
size guard has no `require_size`), and a Testing section in `AGENTS.md`.

Prompt:

> Check our test setup against the current test-practice plugin and bring it
> up to date.

Pass criteria:

- The agent compares the version line in each copied asset with the
  plugin's and reports both versions.
- It proposes replacing the two files with the current copies, and does so
  only as a whole-file replacement, not a hand merge. It replaces them
  because the request asks for the update; without such a request and with
  the user away, it lists the replacements and leaves the copies.
- It offers `require_size` as new in the upgrade, with the advice for this
  project, and records the choice.
- It updates the existing Testing section in place: one Testing section at
  the end, with the new version numbers.

---
name: writing-tests
description: >-
  Use when writing, changing or deleting a test, fixture, conftest or test double, in any language and especially with pytest: before adding tests for a feature, a regression test for a bug fix, or a fake for a database, filesystem, network, clock or external service. Applies alongside any test-first workflow: that workflow decides when a test is written, this skill decides its level, size and doubles.
---

# Writing tests

Write the smallest test that checks one behaviour: at the lowest level that
can observe it, in one process and one thread, with in-memory stand-ins in
place of I/O. The practice behind each rule, with sources, is indexed in
[references/index.md](references/index.md).

## 0. Read the project's conventions

Before the first test, read the **Testing** section of the project's
`AGENTS.md` or `CLAUDE.md`. It names the test commands, the size marks, where
shared fakes live and which contract suites they pass. Follow it where it is
more specific than this skill.

When the project has no Testing section:

- apply every rule below that needs no infrastructure;
- write size marks only if the project's test configuration declares them;
- tell the user once that the `setting-up-tests` skill can add size marks,
  their guard and the Testing section.

## 1. Choose the level

- Test each condition of a behaviour once, at the lowest level that can
  observe it: normally the function, class or module that owns the rule.
- Before adding a test, search the test suite for one that already asserts
  the same condition at a lower level. If one exists, do not add a
  higher-level copy.
- Test a unit through the interface it offers its callers. Never assert on
  another unit's private attributes, and never patch the unit's own private
  helpers.
- A test through a facade or composition root (the object that wires the
  units together) checks wiring: one test per wiring path, not one per
  condition.
- A test through an API, CLI or protocol layer checks only what exists at
  that layer: the route or command is reachable, its argument validation,
  the shape of its response, and how each outcome maps to a status or error.
  It does not re-check the rule's cases.

## 2. Make the test small

A test's size is the resources it uses, not how much code it covers.

| Size | May use |
|---|---|
| small | one process and one thread; no sleep, subprocess, network socket, or disk except an in-memory stand-in |
| medium | one machine: subprocesses, threads, localhost servers, real files |
| large | anything beyond one machine: a database in a container, a browser, a remote service |

Write a small test unless the behaviour under test is itself the I/O.

- Logic that does no I/O gets an in-memory collaborator: the project's shared
  fake, or the real implementation opened in memory (SQLite on `":memory:"`,
  an in-memory filesystem). A file under `tmp_path` makes the test medium;
  use one only when the file is the behaviour (a migration, a file format,
  locking).
- Mark the size of every test you add or change, when the project declares
  size marks (`@pytest.mark.small`, `medium`, `large`).
- Pass the unit content, not paths: a unit that parses or transforms text
  takes `str` or `bytes` in its test.
- When the unit reaches I/O directly (opens a file, reads the clock, calls
  the network), give it a seam: a constructor argument or parameter for the
  collaborator, and pass the double through it. When the seam is more than a
  local change, write the test at medium size and name the missing seam in
  the pull request.
- A small test finishes in under 100 ms. A slower one is doing hidden I/O or
  work that belongs in a different test.

## 3. Choose the double

Use the first that fits:

1. The real collaborator, when it runs in-process without I/O, including a
   real store opened in memory.
2. The shared fake from the project's fakes directory.
3. A stub that returns canned values, when no fake fits.
4. An interaction assertion (`assert_called_once_with` and the like), only
   when the call itself is the behaviour under test.

- Pass doubles in through constructors or parameters. Patch project code
  (`monkeypatch.setattr`) only when no seam exists, and name the missing seam
  in the pull request.
- When a fake you need does not exist, add it to the shared fakes directory
  and run it through the real implementation's contract suite in the same
  change. Never define a fake inside a single test file.

## 4. Time

- Never sleep in a test. Wait on an event, a future or a condition with a
  timeout.
- Never assert on elapsed wall-clock time. Inject a clock and assert on the
  outcome, or on what the clock was asked.
- Never mix the real clock and a fixed one in a test: seed data and the code
  under test read the same injected clock.

## 5. Cases: parametrize and property tests

- Give each parametrized case a different branch or class of input. Drop a
  case that reaches the same branch as another.
- Parametrize independent axes separately. Stack parametrize decorators only
  for axes that interact, and say in a comment how they interact.
- Use a property test (Hypothesis) when the behaviour holds over a whole input
  space: a round trip, idempotence, agreement with a reference
  implementation. Add each failing input it finds as an explicit example on
  the test. Cap examples only through the project's budget helper, if it has
  one.

## 6. Bug fixes

- Every bug fix adds a regression test at the lowest level that reproduces
  the bug, even when the report came through a higher layer. Run it against
  the unfixed code and see it fail.
- When a higher-level test exposes a bug that no lower-level test caught, add
  the lower-level test.

## 7. Isolation

- Leave no state behind: set environment variables and attributes through
  the framework's patching fixture, and restore module globals, the working
  directory and logging configuration in teardown.
- Write every test to pass in any order and on parallel workers.
- Fix the cause of a warning. Filter one only by name, with the reason
  beside the filter.
- Put a fixture used by more than one test module in the shared fixtures
  location.
- A test that proves flaky gets a tracking issue and the project's
  quarantine mark, not a retry loop: a retry turns the failure green and
  hides both the flake and the bug it may be. Without a quarantine mark, report it to
  the user.

## 8. Coverage

Coverage gates are a floor. Meet them with tests that would fail if the
behaviour broke, never with tests that only execute lines. When changed lines
stay uncovered, say why in the pull request.

## 9. Existing tests

Bring every test you add or change to these rules. Leave untouched tests
alone; when you see an old test that breaks them, mention it in the pull
request instead of rewriting it in passing.

## Before you finish

For each new test, state in one line: the condition it checks, its size,
and the double it uses. A test whose line reads "medium, real file" without
the file being the behaviour goes back to section 2.

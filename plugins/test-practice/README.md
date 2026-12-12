# test-practice

Set up a project's tests so they stay small, sized and honest, and write each
test at the right level, with the right size and test double. Mostly Python
and pytest; the rules hold for any language.

## Install

```
/plugin marketplace add pvliesdonk/claude-plugins
/plugin install test-practice
```

## Why it exists

Fresh sessions without this plugin were given small projects and asked to
write tests or set a project's tests up. They got the hygiene right:
literal expected values, an injected clock, strict pytest configuration,
warnings as errors, random order once the suite was green. What they got
wrong was size:

- Asked to test business rules in a notes service, a session put every rule
  test on a real SQLite file in `tmp_path`, although only the migration test
  is about the disk, and its HTTP tests asserted again what the service tests
  had already checked. Its reason: "Most tests call the service directly
  with a real SQLite file in `tmp_path` and a clock I control. That checks
  the SQL and the exact 30-day boundary."
- Asked to set up testing for a new package, a tightened noisy suite and a
  tiny library, none of three sessions declared test sizes or added anything
  that stops a unit test from sleeping, starting a subprocess or opening a
  socket. One of the three left no written record of its choices for the
  next session, and none said why it left a piece out.
- Given a project whose agent instructions named a shared in-memory fake and
  the size marks, a session used both without further guidance. The written
  convention is what made the next test small.

So the plugin does two things: it puts the size infrastructure and a written
Testing section into a project, and it teaches each later test to use them.
The scenarios and their recorded runs are under each skill's `tests/`.

## The two skills

**`setting-up-tests`.** Audits the project (runs the suite once, counts
warnings, checks random order, reads CI), chooses pieces from a table with a
stated reason for each piece adopted and each left out, adopts them, proves
each guard by watching a throwaway test fail, and writes a Testing section
into `AGENTS.md` or `CLAUDE.md` (inside the project-owned block when a
template owns the rest). For pytest it ships four plugins in
`assets/pytest/`, copied into the project unchanged and configured through
ini options:

- `size_guard.py`: a test marked `small` fails if it sleeps or starts a
  subprocess, thread or network socket; with `require_size = true`, every
  test must carry a size.
- `large_tests.py`: marks a test `large` by the fixtures or marks it uses.
- `quarantine.py`: a quarantined test must name its tracking issue.
- `hypothesis_budget.py`: a `nightly` profile and an `examples(n)` helper
  that scales a test's own cap with the profile.

It describes what CI should run per size and schedule, with illustrative
GitHub Actions examples, and leaves the workflows to the project.

**`writing-tests`.** Reads the project's Testing section, then decides the
level (each condition once, at the lowest level that can observe it), the
size (small unless the behaviour is the I/O; a real store opened in memory
counts as in-process), the double (real, shared fake, stub, interaction
check, in that order), time (no sleeps, an injected clock), cases, bug-fix
regressions, isolation and coverage. Seven reference pages in
`references/` record the published practice behind each rule, with sources;
`references/index.md` maps every rule to its page and section.

## Running the asset tests

The pytest plugins have their own `pytester` tests. The catalog's CI does not
run them; run them by hand after changing an asset:

```bash
cd plugins/test-practice/skills/setting-up-tests/assets/pytest
uv run -q --with pytest --with hypothesis --with pytest-asyncio --with pytest-timeout pytest tests -q
```

The assets should also pass mypy, since projects type-check their `tests/`:

```bash
uv run -q --with mypy --with pytest --with hypothesis mypy --ignore-missing-imports size_guard.py quarantine.py large_tests.py hypothesis_budget.py
```

Each asset carries a line `Part of the test-practice plugin, version X`; bump
it with the plugin version when the asset changes, so a project's re-run of
`setting-up-tests` can offer the upgrade.

## Origin

The practice, the reference pages and the four plugins were built in
`pvliesdonk/markdown-vault-mcp` in December 2026, after agents kept writing
every test as an integration-scale test against live data. This plugin is the
general version, with that project's wiring removed; the catalog copy of the
assets is now the canonical one.

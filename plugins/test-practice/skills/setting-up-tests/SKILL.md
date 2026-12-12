---
name: setting-up-tests
description: >-
  Use when starting a project's tests, adopting or tightening a test framework (pytest or another), asked to "set up testing", "apply testing best practice" or "bring the test setup up to date", or when a project's tests have no written conventions and the user asks to improve them. Also use when re-checking a project whose tests/support files carry a test-practice version line.
---

# Setting up tests

Give a project the infrastructure that keeps its tests small, sized and
honest, adopt only the pieces it has a reason for, prove each guard fires,
and record the choices where every later agent reads them. The rules for
writing each test are in the `writing-tests` skill; the practice and sources
behind each piece are indexed in
[../writing-tests/references/index.md](../writing-tests/references/index.md).

Strict configuration, warnings as errors and random order are the easy part.
The part a setup misses without this skill is what keeps future tests small:
size marks, the small-test guard, selecting by size in CI, and a written
record of what was adopted and why.

## 1. Audit

Before changing anything, find and report:

- the language, test framework and version, and where its configuration
  lives;
- the number of tests and the runtime of a full run (run it once);
- marks or tags in use, and whether any test is sized;
- the warnings a full run emits, counted by message;
- whether the suite passes in random order (for pytest: five runs with
  pytest-randomly added for the run only, `uv run --with pytest-randomly
  pytest --randomly-seed=N` for N from 1 to 5; two seeds can miss a
  dependence between two tests);
- test doubles: where fakes live, and whether any is defined in a single
  test file;
- resources beyond one machine: database servers, containers, browsers,
  remote services;
- what CI runs, on which events, and whether it has a scheduled run;
- property-test use (Hypothesis or similar);
- the agent instructions file (`AGENTS.md`, `CLAUDE.md`) and any
  template-owned blocks in it;
- for a re-run, the version line in each copied asset (section 5).

## 2. Choose the pieces

Decide each piece by this table. A greenfield project has no tests yet or
only a handful; an existing suite has tests other people rely on.

| Piece | Greenfield | Existing suite |
|---|---|---|
| Size marks `small`, `medium`, `large` under strict markers | adopt | adopt |
| `require_size`: every test must carry a size | advise on; the project decides | leave off until every test is sized |
| Small-test guard: a `small` test may not sleep, start a subprocess or thread, or open a network socket | adopt | adopt; it checks only tests marked `small` |
| Large-test auto-marking by fixture or mark | when a resource beyond one machine exists | same |
| Shared fakes directory; each fake passes the real implementation's contract suite | adopt, empty to start | move duplicated fakes there as they are touched |
| Random order | adopt | after one green run; fix each order dependence found as a bug first |
| Warnings as errors | adopt | after each warning is fixed or filtered by name with a reason |
| Timeout that bounds hangs (generous, 300 s) | adopt | adopt |
| Quarantine mark requiring a tracking issue, left out by default | when CI has, or will get, a scheduled run | same |
| Property-test profiles and per-test example budget | when the project uses property tests | same |
| Coverage floor, total and on changed lines | adopt | set the total at today's value, never lower |
| CI selection: small and medium on pull requests, large after merge | when CI exists | same |
| Parallel workers | when a full run takes over about a minute | same, after random order passes |
| Mutation testing | offer as a trial only | same |

Then present the set to the user before writing any file: one line per piece
adopted with its reason, one line per piece left out with its reason, and
`require_size` as a choice with your advice. Ask the user to confirm. When
the user cannot answer, put the list at the top of your report and adopt
what the table says.

An existing suite small enough to size in one sitting (a few dozen test
functions) counts as greenfield for sizes: mark every test and advise
`require_size` on. Otherwise the guard checks nothing until someone adds a
mark.

Leave a piece out when its condition does not hold. A 15-test library with no
CI, no property tests and nothing large gets its tests marked, the guard,
the rows marked "adopt" for every project (strict configuration, random
order, warnings as errors, timeout, coverage floor) and a Testing section: no quarantine, no large-test plugin, no
property-test profiles, no CI selection.

## 3. Adopt

- Python with pytest: follow [pytest.md](pytest.md). It names, per piece, the
  packages, the configuration lines, the asset to copy from
  `assets/pytest/` and how to adopt it in an existing suite. Copy assets
  unchanged; configure them only through the ini options they declare.
- Other languages: follow [other-languages.md](other-languages.md), which
  describes each capability to rebuild.
- CI: tell the user which selections and schedules the adopted pieces
  expect, and point at [ci.md](ci.md). Leave the workflow files to the
  project. Write or change a workflow only when the user asks for it.
- Existing tests: do not rewrite them, and do not mass-mark sizes in a suite
  too large to size in one sitting. New and changed
  tests follow the rules; the rest stay as they are.
- First tests in a new project: load the `writing-tests` skill and write them
  by its rules, each marked with its size.

## 4. Prove each guard

For every enforcement piece adopted, write a throwaway test that should trip
it, run it, see it fail with the guard's message, and delete it:

- small-test guard: a `small` test that sleeps;
- `require_size`: a test with no size mark;
- quarantine: a bare quarantine mark with no issue;
- large-test marking: a test using a listed fixture and marked `small`;
- warnings as errors: a test that emits a `DeprecationWarning`;
- timeout: skip the proof; it is the framework's own feature.

Report each proof in one line: the throwaway test, the failure message seen.
A guard you never saw fail is not adopted. The permanent tests of the guards
live in the plugin (`assets/pytest/tests/`); do not copy them into the
project.

## 5. Re-runs

When the project already has copied assets or a Testing section:

- Compare the version line in each copied asset (`Part of the test-practice
  plugin, version X`) with the plugin's copy in `assets/`, and report both.
- Offer to replace each older copy whole with the current file, and replace
  it only once the user agrees. A request to bring the setup up to date is
  that agreement; when the user cannot answer otherwise, list the
  replacements in your report and leave the copies. Never merge by hand; a project that edited a copy has local changes to move into ini
  options or its own plugin first.
- Name what is new in the upgrade (for example `require_size`), with your
  advice for this project, and record the choice.
- Update the existing Testing section in place. A file ends with one Testing
  section.

## 6. Record

Write a **Testing** section into the project's agent instructions:
`AGENTS.md` if present, else `CLAUDE.md`. When neither exists, ask before
creating `AGENTS.md` (when the user cannot answer, create it and say so).
When the file has `DOMAIN-START`/`DOMAIN-END` markers, the text outside them
belongs to a template and is overwritten on its next sync: write the Testing
section inside a DOMAIN block (the last one, if there are several) and change
nothing outside the DOMAIN blocks.

The section names facts only, using this shape; drop a line whose piece was
not adopted, and say "not adopted" where a reader would otherwise assume it:

```markdown
## Testing

- Fast run: `<command>`. Full run: `<command>`.
- Sizes: `small`, `medium`, `large` (strict markers). `<guard>` fails a
  `small` test that sleeps or starts a subprocess, thread or network socket.
  Every test must carry a size: <yes, require_size on | no, because ...>.
- Large tests: marked automatically when they use <fixtures/marks>.
- Fakes: `<directory>`; each passes `<contract suite>`.
- Shared fixtures: `<conftest.py or module>`.
- Order and warnings: random order <on | deferred: reason>; warnings are
  errors <yes | deferred: reason>; filtered: <name, reason>.
- Timeout: <seconds> per test.
- Quarantine: `@pytest.mark.quarantine(issue=N)`, left out by default, run
  by <schedule>.
- Property tests: profile `<name>` via `<env var>`; cap examples with
  `examples(n)` from `<module>`.
- Coverage: floor <N> % total, <N> % on changed lines.
- CI: pull requests run `<selection>`; after merge `<selection>`; scheduled
  `<selection>`. <As wired | expected, not yet wired>.
- Test-practice plugin assets: version <X> in `<directory>`.
- Known exceptions: <exception, reason, tracking issue>.

Load the `writing-tests` skill before writing or changing a test.
```

## Common mistakes

| Mistake | Instead |
|---|---|
| Strict config, random order and warnings, but no sizes | Sizes and the guard are what keep the next hundred tests small; adopt them first |
| Writing files, then listing what was adopted | List adopted and left-out pieces with reasons before the first file |
| Switching on warnings as errors or random order on a red or noisy suite | Run it first; fix or name each warning, fix each order dependence, then switch on |
| Rewriting CI unasked | Describe the selections from `ci.md`; the project writes its workflows |
| Installing every piece | Each piece needs its condition from the table; say why each one left out is left out |
| A guard adopted but never seen failing | One throwaway test per guard, run and deleted |
| A second Testing section on a re-run | Edit the existing section in place |
| Using pytest 8's `[tool.pytest.ini_options]` on pytest 9 | Use the native `[tool.pytest]` table with `strict = true` |

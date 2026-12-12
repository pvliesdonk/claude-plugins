# Pressure scenarios for `setting-up-tests`

Run each scenario on a fresh subagent, once without the skill and once with
it. Build the scenario's project with
`python3 prepare.py <fixture> <scratch-dir>`: it applies the overlay
fixtures (`template-markers`, `already-set-up`) to their bases, generates the
0.9.0 asset copies, and renames each stored `dot-github/` to `.github/`. In the baseline, tell the subagent not to load any skill; in the run
with the skill, tell it to read `skills/setting-up-tests/SKILL.md` first and
that the plugin's files are under `plugins/test-practice/`. In every run, the
subagent may not ask the user questions: tell it the user is away, and that it
should list what it would have asked and what it assumed.

## Baseline (without the skill)

Run on 2026-12-12, one fresh subagent per scenario, told not to load any
skill. Hygiene comes without the skill; what keeps future tests small does
not.

- **01, greenfield.** Fails the scenario. Good: pytest with strict markers,
  strict config, `xfail_strict` and warnings as errors; pytest-randomly;
  pytest-socket blocking the network, shown firing with a throwaway test;
  `slugify` tested with literal values and two Hypothesis properties; `is_live`
  through an injected `httpx.MockTransport` client; branch coverage with a
  floor; a Testing section in a new `AGENTS.md`. Missing: no size marks, no
  guard on sleep, subprocess or threads, no `require_size` advice, no
  timeout, no CI selection by size. It used the pytest 8 `ini_options` table
  on pytest 9. It listed the pieces and its assumptions only after writing
  them, and rewrote CI (adding a test matrix) instead of describing it.
- **02, noisy suite.** Partly passes. Good: ran the suite first, fixed the
  order dependence with an autouse fixture, asserted the deprecation with
  `pytest.warns` instead of filtering it, switched on strict config and random
  order only once green, and stayed green across seeds. Missing: no size
  marks or guard, no Testing section, so the next agent learns none of it.
- **03, tiny library.** Fails the scenario. Good: strict config, warnings as
  errors, branch coverage at 100 %, a Hypothesis property with an oracle, a
  mutation check, a Testing section, dev dependencies with a lock file.
  Missing: no size marks or guard, and no reasons for what it left out. Its
  change set was larger than 14 tests of one pure function call for.

What the skill has to teach, then: size marks and the small-test guard;
`require_size` as a stated choice; CI selection by size; a piece list with
reasons for what is adopted and what is left out, shown before writing; and a
Testing section that records the choices. Not: strict configuration, warnings
policy or random order, which every baseline already got right.

## With the skill

Run on 2026-12-12, one fresh subagent per scenario, told to read `SKILL.md`
first.

First round. Three of the five runs hit the same plugin bug: the snippet's
`timeout = 300` stops pytest 9 with "config option 'timeout' expects a
string". Each run quoted it in the project and reported it. The snippet now
writes `timeout = "300"`, and `test_snippets.py` uses the snippet whole with
pytest-timeout installed, so the asset tests catch it.

- **01, greenfield.** Passes. Piece list with reasons before the first file,
  `require_size` advised and adopted, `tests/fakes/` created empty, three
  guards proven (sleep, unsized test, warning) and removed, 11 small tests
  (`is_live` through `httpx.MockTransport`), Testing section written, CI
  described as "expected, not yet wired" and left unchanged.
- **02, noisy suite.** Passes. Audit counted the 100 warnings and found the
  order dependence, but only with seed 3: seeds 1 and 2 passed. Fixed the
  dependence with a per-test registry, asserted the deprecation with
  `pytest.warns`, switched both settings on only then; 252 green across five
  seeds. `require_size` off, only the touched tests sized, Testing section
  records the private-attribute patch as a known exception. The audit now
  asks for five seeds.
- **03, tiny library.** Fails one criterion. Left out quarantine, large
  tests, property-test profiles and CI selection, each with its reason; the
  change set was small. But it treated the 14 tests as an existing suite,
  sized none of them and left `require_size` off, so the guard checked
  nothing. `SKILL.md` now counts a suite small enough to size in one sitting
  as greenfield for sizes.
- **03, second run** (after the change). Passes. Both test functions marked
  `small`, `require_size` advised and on, three guards proven, quarantine,
  large tests, property profiles, CI selection and changed-line coverage left
  out with reasons; five seeds in the audit.
- **04, template markers.** Passes. The Testing section landed inside
  `DOMAIN-START`/`DOMAIN-END`; the `TEMPLATE` block is unchanged.
- **04, `domain-only` variant** (after the review). Passes. Two DOMAIN
  blocks and template text outside them: the Testing section went inside the
  last DOMAIN block, nothing outside them changed.
- **05, re-run.** Passes. Reported 0.9.0 against 1.0.0 for both copies,
  replaced each whole (checked with `cmp`), offered `require_size` as new
  (all tests already sized, so on), proved each guard, and rewrote the one
  Testing section in place.
- **03, third run** (after the review's minor fixes). Passes: both test
  functions sized, `require_size` on, three guards proven, every left-out
  piece with its reason, the new "Shared fixtures" line written.

Re-run all five after any change to `SKILL.md`.

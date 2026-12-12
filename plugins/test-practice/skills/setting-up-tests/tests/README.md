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

To be filled in from the runs.

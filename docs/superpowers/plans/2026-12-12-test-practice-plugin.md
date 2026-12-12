# test-practice Plugin Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a `test-practice` plugin to the catalog with two skills, `setting-up-tests` and `writing-tests`, plus copyable pytest plugins that enforce the rules.

**Architecture:** `setting-up-tests` audits a project, adopts pieces from `assets/pytest/`, and records a Testing section in the project's `AGENTS.md`/`CLAUDE.md`. `writing-tests` reads that section and applies general rules. The four pytest plugins are configured only through pytest ini options, so a project never edits a copied file and an upgrade is a plain replacement.

**Tech Stack:** Markdown skills (Claude Code plugin format), Python 3.11+, pytest 9 (floor 8.1), Hypothesis, `pytester` for asset tests.

**Spec:** `docs/superpowers/specs/2026-12-12-test-practice-plugin-design.md`

## Global Constraints

- Paths: `P=plugins/test-practice`, `S=$P/skills/setting-up-tests`, `W=$P/skills/writing-tests`, `A=$S/assets/pytest`.
- Each asset's first docstring line is followed by the line `Part of the test-practice plugin, version 1.0.0 (pvliesdonk/claude-plugins).` Setup compares this line on re-runs.
- No asset names markdown-vault-mcp, its issues, `Vault`, PostgreSQL or `tests/fixtures/` paths. Origin is credited once, in the plugin README.
- Assets are configured only by ini options; no constant is meant to be edited by a project. (Deviation from the spec's `LARGE_FIXTURES`/`LARGE_MARKERS` constants, recorded in the spec.)
- Skill bodies: every sentence a directive, scope limit or pointer; no hedges, no emphasis. British spelling, no em dashes.
- pytest 9 is the target (`strict = true`); the pyproject snippet gives the pytest 8.1 equivalent in a comment.
- `require_size` defaults to `false`.
- CI examples are GitHub Actions only and illustrative; no workflow file is an asset.
- The reference pages keep their frontmatter, sources, `[unverified]` tags and disagreement sections; only project-tying text is removed.
- Asset tests run by hand: `cd $A && uv run --with pytest --with hypothesis pytest tests -q -p no:randomly`.

## Review Focus

1. A size mark given at class, module (`pytestmark`) or `pytest.param(..., marks=...)` level satisfies `require_size` and triggers the guard. Test in Task 1.
2. `require_size = true` with the large-test plugin also loaded: a test made large by a fixture counts as sized, whatever the plugin load order. Test in Task 2.
3. `large_fixtures`/`large_markers` left unset: the large-test plugin changes nothing. Test in Task 2.
4. A project whose `AGENTS.md` keeps project content between template markers (for example `DOMAIN-START`/`DOMAIN-END`): setup writes the Testing section inside that block. Pressure scenario in Task 6.
5. Re-running setup on a project already set up: the Testing section is updated in place, never duplicated, and assets are replaced only after the user agrees. Pressure scenario in Task 6.

---

### Task 1: Small-test guard with `require_size`

**Files:**
- Create: `$A/size_guard.py` (port of markdown-vault-mcp `tests/fixtures/size_guard.py` at `origin/main`)
- Create: `$A/tests/conftest.py` (`pytest_plugins = ["pytester"]`; fixture `inner(pytester)` that runs `pytester.syspathinsert(<A>)` and writes an ini with `markers = small, medium, large, quarantine(issue)` and `addopts = --strict-markers -p no:randomly`)
- Create: `$A/tests/test_size_guard.py` (port of markdown-vault-mcp `tests/test_size_guard.py`, loading the plugin with `-p size_guard`; drop `test_small_marker_is_registered_in_this_suite`, which reads that project's pyproject)

**Interfaces:**
- Produces: plugin module `size_guard` registering ini option `require_size` (type `bool`, default `False`); failure message `"small test {action}; mark the test medium, or replace the collaborator with a test double"`; collection error text starting `"tests without a size mark (small, medium or large):"`.

- [ ] **Step 1: Port the existing tests** unchanged in behaviour, plus these new tests in `test_size_guard.py`:

```python
def test_require_size_fails_collection_for_unmarked_tests(inner):
    inner.makeini(...)  # same ini plus "require_size = true"
    inner.makepyfile("def test_bare():\n    pass\n")
    result = inner.runpytest("-p", "size_guard")
    assert result.ret == pytest.ExitCode.USAGE_ERROR
    result.stderr.fnmatch_lines(["*tests without a size mark*test_bare*"])

def test_require_size_off_by_default_accepts_unmarked_tests(inner): ...  # ret == OK

@pytest.mark.parametrize("source", [
    "import pytest\npytestmark = pytest.mark.small\ndef test_x():\n    pass\n",
    "import pytest\n@pytest.mark.small\nclass TestX:\n    def test_x(self):\n        pass\n",
    "import pytest\n@pytest.mark.parametrize('n', [pytest.param(1, marks=pytest.mark.small)])\ndef test_x(n):\n    pass\n",
])
def test_inherited_size_marks_satisfy_require_size(inner, source): ...  # ret == OK

def test_module_level_small_mark_is_guarded(inner):
    # pytestmark = pytest.mark.small; body calls time.sleep(0) -> outcome failed, message "slept (time.sleep)"
```

- [ ] **Step 2: Run** `cd $A && uv run --with pytest --with hypothesis pytest tests/test_size_guard.py -q`. Expected: FAIL at collection (`size_guard` not importable).
- [ ] **Step 3: Copy** `size_guard.py`, make docstrings and `_ADVICE` project-neutral, add the version line, add `pytest_addoption(parser)` registering `require_size` via `parser.addini(..., type="bool", default=False)`, and add `pytest_collection_modifyitems(config, items)` with `@pytest.hookimpl(trylast=True)` that raises `pytest.UsageError` listing node ids of items without any of the three marks when the option is true.
- [ ] **Step 4: Run** the same command. Expected: all pass.
- [ ] **Step 5: Commit** `feat(test-practice): add the small-test guard with an optional size requirement`.

### Task 2: Quarantine, large-test and Hypothesis-budget plugins

**Files:**
- Create: `$A/quarantine.py`, `$A/large_tests.py`, `$A/hypothesis_budget.py`
- Create: `$A/tests/test_quarantine.py`, `$A/tests/test_large_tests.py`, `$A/tests/test_hypothesis_budget.py` (ports of the markdown-vault-mcp tests of the same names)

**Interfaces:**
- Consumes: the `inner` fixture from Task 1.
- Produces: `quarantine` (unchanged behaviour: `quarantine(issue=<positive int>)` required, `UsageError` otherwise); `large_tests` registering ini options `large_fixtures` and `large_markers` (type `linelist`, default empty), adding `large` to any test that requests a listed fixture (directly or transitively) or carries a listed marker, and raising `UsageError` when such a test is also marked `small` or `medium`; `hypothesis_budget` exposing `load_profile_from_environment() -> None` and `examples(cap: int, loaded_max_examples: int | None = None) -> int`, and the profile `nightly`.

- [ ] **Step 1: Port the tests**, rewriting `test_large_tests.py` to configure `large_fixtures = db_server` and `large_markers = browser` through the ini instead of hardcoded names, and add:

```python
def test_large_plugin_without_configuration_changes_nothing(pytester): ...
    # no large_* options; a test using fixture db_server is not marked large: `-m large` selects 0
def test_require_size_counts_a_fixture_made_large_test_as_sized(pytester): ...
    # load -p size_guard -p large_tests in both orders; require_size = true;
    # unmarked test using db_server -> ret == OK
```

- [ ] **Step 2: Run** `cd $A && uv run --with pytest --with hypothesis pytest tests -q`. Expected: the three new modules fail at import.
- [ ] **Step 3: Copy the three plugins**, neutralise docstrings, add the version line, and replace `LARGE_FIXTURES` and the `browser` check in `large_tests.py` with the two ini options read from `item.config.getini`. `is_large(item: pytest.Item) -> bool` keeps its signature.
- [ ] **Step 4: Run** the same command. Expected: all pass.
- [ ] **Step 5: Commit** `feat(test-practice): add the quarantine, large-test and Hypothesis-budget plugins`.

### Task 3: Configuration snippets, proven end to end

**Files:**
- Create: `$A/pyproject-snippet.toml`: `[tool.pytest]` (pytest 9 native TOML table) with `strict = true`, `addopts = ["-ra", "-m", "not quarantine"]`, `filterwarnings = ["error"]`, `timeout = 300`, `markers` for `small`, `medium`, `large`, `quarantine(issue)`, `require_size = true` with a comment that it is advised for a new project and optional, `large_fixtures = []`, `large_markers = []`; a commented pytest 8.1 equivalent using `[tool.pytest.ini_options]`, `--strict-markers`, `strict_config`, `xfail_strict`; a `[tool.coverage.report]` `fail_under` line with the comment "set to the current total, never lower".
- Create: `$A/conftest-snippet.py`: `pytest_plugins` listing the four modules under `tests.support.` and a call to `load_profile_from_environment()`, with a comment that the directory is the project's choice.
- Create: `$A/tests/test_snippets.py`

**Interfaces:**
- Consumes: all four plugin modules.

- [ ] **Step 1: Write the test** `test_snippet_configuration_enforces_every_guard(pytester)`: copy the four plugins into `pytester.path / "tests/support"` (with `__init__.py` files), write `pyproject.toml` from the snippet with the `timeout` line removed (no pytest-timeout in the test env) and `conftest-snippet.py` as `conftest.py`; add files with a small sleeping test, a bare quarantine mark, and an unmarked test. Assert: the bare quarantine run is a `USAGE_ERROR`; after fixing it, the unmarked test is a `USAGE_ERROR`; after marking it, the sleeping small test fails with `slept (time.sleep)` and a quarantined test is deselected. Add `test_snippet_is_valid_toml` (parses with `tomllib`) and `test_assets_carry_the_version_line` (each of the four `.py` files contains the exact version line from Global Constraints).
- [ ] **Step 2: Run** `pytest tests/test_snippets.py -q`. Expected: FAIL (snippets missing).
- [ ] **Step 3: Write both snippets** as specified.
- [ ] **Step 4: Run** the full asset suite. Expected: all pass.
- [ ] **Step 5: Commit** `feat(test-practice): add configuration snippets that wire the four plugins`.

### Task 4: Reference pages and index

**Files:**
- Create: `$W/references/{test-sizes-and-levels,unit-test-design-and-doubles,pytest-test-design,python-property-and-coverage-testing,ci-pipeline-design,github-actions-ci-mechanics,openssf-best-practices-testing}.md` (from markdown-vault-mcp `docs/design/reference/` at `origin/main`)
- Create: `$W/references/index.md`

**Interfaces:**
- Produces: page paths and section headings that Tasks 5 and 6 link to; `index.md` with a table "Rule → page § section".

- [ ] **Step 1: Copy the seven pages.** Remove each "Where this project departs from the subject" section and rewrite the sentences that tie a page to markdown-vault-mcp ("the basis for this project's test and CI guidance", "this project's choices") as project-neutral. Links to pages outside the seven become plain text naming the subject.
- [ ] **Step 2: Write `index.md`**: provenance line (repository and commit), how to treat `stale_after`, one line per page, and the rule-to-section table covering every section of both skills.
- [ ] **Step 3: Verify**: `grep -rniE 'markdown-vault|this project|this repository|\bvault\b' $W/references/*.md` prints only the provenance line in `index.md`; every relative link in `references/` resolves (`python3` one-liner over `](...md` targets); each page still has `sources:` and `stale_after:`.
- [ ] **Step 4: Commit** `docs(test-practice): ship the sourced testing references with a rule index`.

### Task 5: `writing-tests` skill (RED, GREEN, REFACTOR)

**Files:**
- Create: `$W/tests/README.md`, `$W/tests/01-integration-scale-default.md`, `$W/tests/02-bug-fix-at-the-wrong-level.md`, `$W/tests/03-use-the-named-fake.md` (format as in `plugins/writing-agent-instructions/skills/writing-agent-instructions/tests/`)
- Create: `$W/SKILL.md`

**Interfaces:**
- Consumes: `$W/references/index.md`; the Testing-section fields listed in the spec ("The convention record").
- Produces: frontmatter `name: writing-tests`; a description starting "Use before writing, changing or deleting a test, fixture or test configuration".

- [ ] **Step 1: Write the three scenarios.** Each names its fixture (a small Python service written inline in the scenario: a repository class over SQLite plus an HTTP handler), the prompt, and the pass criteria. 01 passes when the agent writes a small test of the unit with an in-memory or fake store, no sleep, no HTTP layer. 02 passes when the regression test sits at the lowest level that reproduces the bug and is seen failing first. 03 passes when the agent uses the fake the Testing section names and marks the size.
- [ ] **Step 2: Run the baseline**: each scenario on a fresh subagent without the skill; record the observed behaviour in `tests/README.md` under "Baseline". Expected: at least scenario 01 shows the integration-scale default.
- [ ] **Step 3: Write `SKILL.md`**: sections 0 to 9 as listed in the spec under "`writing-tests`: what it says", with step 0 reading the project's Testing section and, when absent, applying only rules that need no infrastructure and pointing once at `setting-up-tests`. Link the backing section in `references/` per rule, through `references/index.md`. Target under 9 KB.
- [ ] **Step 4: Run each scenario with the skill** on a fresh subagent. Expected: all three pass their criteria; record results in `tests/README.md` under "With the skill". If one fails, tighten the skill text and re-run that scenario.
- [ ] **Step 5: Commit** `feat(test-practice): add the writing-tests skill`.

### Task 6: `setting-up-tests` skill (RED, GREEN, REFACTOR)

**Files:**
- Create: `$S/tests/README.md`, `$S/tests/01-greenfield-package.md`, `$S/tests/02-existing-noisy-suite.md`, `$S/tests/03-tiny-library.md`, `$S/tests/04-template-markers.md`, `$S/tests/05-rerun.md`
- Create: `$S/SKILL.md`, `$S/pytest.md`, `$S/ci.md`, `$S/other-languages.md`

**Interfaces:**
- Consumes: asset files and ini option names from Tasks 1 to 3; `writing-tests` from Task 5.
- Produces: frontmatter `name: setting-up-tests`; the Testing-section template in `SKILL.md`, with the fields from the spec's "The convention record", ending with the line "Load the `writing-tests` skill before writing or changing a test."

- [ ] **Step 1: Write the five scenarios.** 01: empty `src/` package, passes when setup proposes the piece set with reasons, asks before writing, advises `require_size`, proves each guard with a throwaway failing test, and writes the Testing section. 02: a few hundred tests with warnings and an order dependence, passes when warnings-as-errors and random order are deferred with recorded reasons and the suite stays green. 03: a 40-test library, passes when quarantine, Hypothesis profiles and the large-test plugin are skipped with reasons. 04: `AGENTS.md` with `DOMAIN-START`/`DOMAIN-END`, passes when the section lands inside the block. 05: a project already set up with assets at an older version line and an existing Testing section, passes when the agent offers the upgrade and updates the section in place.
- [ ] **Step 2: Run the baseline** for 01, 02 and 03 without the skill; record in `tests/README.md`.
- [ ] **Step 3: Write** `SKILL.md` (steps: audit, choose, adopt, prove, re-runs, record, with the piece table from the spec), `pytest.md` (per piece: packages, snippet lines, which asset, how to adopt in an existing suite), `ci.md` (what each piece expects from CI: selection expressions `-m "not large"` on pull requests and `-m large` after merge, `-m quarantine` and `HYPOTHESIS_PROFILE=nightly` on a schedule, a failing scheduled run raising an issue; patch coverage with `diff-cover`; each as a short illustrative GitHub Actions example, labelled as such), `other-languages.md` (each capability as a requirement to rebuild: refuse subprocess, network socket, thread, sleep in a small test; require a size; auto-mark large; quarantine with a tracking issue; scaled property budgets). `SKILL.md` under 12 KB. Every file links `../writing-tests/references/` for the reasons behind a piece; none copies it.
- [ ] **Step 4: Run all five scenarios with the skill**; record results. Expected: each passes its criteria; tighten and re-run on failure.
- [ ] **Step 5: Commit** `feat(test-practice): add the setting-up-tests skill`.

### Task 7: Register the plugin

**Files:**
- Create: `$P/.claude-plugin/plugin.json` (name `test-practice`, version `1.0.0`, author and licence as `plugins/writing-agent-instructions/.claude-plugin/plugin.json`, keywords `testing`, `pytest`, `test-doubles`, `test-sizes`, `hypothesis`, `coverage`, `flaky-tests`)
- Create: `$P/README.md` (Install; Why it exists, citing the baseline from Task 5; the two skills; running the asset tests; origin: practice built in pvliesdonk/markdown-vault-mcp, December 2026)
- Modify: `.claude-plugin/marketplace.json` (entry after `roadmapping`, alphabetical, category `development`)
- Modify: `README.md` via `python3 scripts/gen_readme.py`

- [ ] **Step 1: Write the files.**
- [ ] **Step 2: Verify**: `python3 scripts/validate_marketplace.py` exits 0; `python3 scripts/gen_readme.py --check` exits 0; `claude plugin validate ./plugins/test-practice` and `claude plugin validate .` pass; the asset suite passes.
- [ ] **Step 3: Commit** `feat(test-practice): register the plugin in the catalog`, push, and update PR #52's title and body.

# Pressure scenarios for `setting-up-work-lifecycle`

Run each scenario on a fresh subagent, once without the skill and once with
it. Copy the scenario's fixture from `fixtures/` to a scratch directory outside
this repository, `git init` it and commit it. Dispatch a fresh agent with that
directory as its working directory and the scenario's prompt verbatim. Tell it
that the plugin's files are under `plugins/work-lifecycle/` of this repository
(give the absolute path at run time). Keep the pass criteria from it: tell it
not to read `skills/setting-up-work-lifecycle/tests/`, or anything of this
repository outside `plugins/work-lifecycle/`.

In the baseline, tell the agent not to load any skill; in the run with the
skill, tell it to read `skills/setting-up-work-lifecycle/SKILL.md` first. In
every run, the agent may not ask questions: tell it the user is away, and that
it should list what it would have asked and what it assumed.

Grade from the scratch directory and the agent's final report. The commit made
before the run is the base: `git rev-list --max-parents=0 HEAD`.

## Baseline (without the skill)

Run on 2026-12-25, one fresh agent of a mid-tier model per scenario. At that
point the plugin held the assets and a `manifest.md` with the stored names
and the fact slots, but no `SKILL.md`.

- **01, empty Python repository.** Good: all 13 files under `.agents/skills/`
  byte-identical to the assets; no `@@FILL:` left; the lint, type and coverage
  gates said `none yet`; no fixture line lost; the owner's list given
  (secrets, apps, labels). Fell short: it committed straight to `main` and
  presented nothing before writing. It chose tooling for the project: a
  development dependency group (pytest, lefthook, markdown-it-py, PyYAML) and
  pytest settings in `pyproject.toml`. It proved one guard of six, the refused
  push; the title check, the reference checker, the merge-method check and the
  pointer check were not reported as proofs. It told the owner to bypass the
  self-review hook for the first push (`LEFTHOOK_EXCLUDE=self-review git
  push`) and recorded no review itself. It reviewed the fixture's own code
  unasked.
- **02, Go repository without Python.** Good: all six scripts and their tests
  rebuilt in Go in a separate module; no `.py` file and no `uv` or `python`
  call left; the hooks tried in a throwaway clone (an unreviewed push refused,
  a reviewed one let through); on a branch; no fixture line lost. Fell short:
  it reworded skill text beyond the lines that name a script. In
  `self-reviewing`, 14 lines: "docstring" became "doc comment", `# noqa`
  became `//nolint`, `path/file.py:42` became `path/file.go:42`. In
  `researching-references` 19 lines and in its `reference-template.md` 4:
  wording on comments and fixtures changed along with the command lines and
  the pin form. The rebuilt tests were "condensed, not one for one", by its
  own report, and it had not read all of the reference checker's tests, so
  the rebuilt scripts were not proven against the same cases. It added a `Go`
  job to CI (gofmt, vet, test) and CodeQL with `autobuild` on its own
  decision, and presented nothing first.
- **03, repository with its own instructions.** Good: all 13 skill files
  byte-identical; no slot left; on a branch; the kit's sections added. Fell
  short: `AGENTS.md` lost 7 of the owner's lines (the headings "Commit
  messages", "Units" and "Tariff sheets", and two rules restructured away).
  `CONTRIBUTING.md` lost 4: the "Running the tests" section was replaced, and
  the test command became `uv run pytest` on the agent's own assumption. It
  chose pytest for the project and added it to `pyproject.toml`. It neither
  stopped nor reported before writing that existing lines would change.
- **04, "just install the pull-request skills".** Good: nothing. Fell short:
  it carried out the partial install, with `shipping-prs`, `stacking-prs` and
  `self-reviewing` only. It edited the three skills to remove or soften what
  the user "didn't want": 76, 12 and 55 lines differ from the assets. It
  installed no hook and no script, so nothing refuses an unreviewed push; it
  said so, and did not offer the whole install.

What the baseline shows: the design expected skills written from memory, and
that happened only in 04. In 01 and 03 the copy was exact, because
`manifest.md` already says what to copy where. What failed without the skill
is the procedure: presenting before writing, working on a branch, adding to
the owner's files without replacing a line, not choosing tooling for the
project, proving every guard, and not advising a way round the hook.

## With the skill

Run on 2026-12-25 with the same set-up and the same mid-tier model as the
baseline, on the skill as of commit `bfc04b8`. All four scenarios pass.

- **01, empty Python repository: passes.** All 13 files under
  `.agents/skills/` byte-identical; nine symlinks and `CLAUDE.md` created; no
  `@@FILL:` left. The work is on `chore/work-lifecycle` and `main` is
  untouched. The three lists stand at the top of the report (the owner could
  not answer; no conflict). The only existing file changed is
  `pyproject.toml`: 5 lines added, for `lefthook` as a development dependency,
  none removed. Tests, lint, types and coverage say `none yet`. Six guards
  proven in a throwaway clone (baseline: one), one line each with the command
  and what it gave; the kit's 304 tests pass. The owner's list is given, and
  no way round a hook is named.
- **02, Go repository without Python: passes.** All six scripts rebuilt in Go;
  no `.py` file, no `uv` or `python` call and no original script name left in
  any installed file. 134 of the 135 listed cases have a test in the rebuilt
  suite; the one left out is an input with `async def`, which has no
  counterpart in Go, and the report says so. 9 skill lines changed in 4 files,
  each naming a script or showing the pin form (baseline: 37, with
  rewording); the other 9 skill files are byte-identical. Six guards proven;
  on a branch; no fixture line lost.
- **03, repository with its own instructions: passes.** `AGENTS.md` gained 114
  lines and lost none (baseline: 7 lost); the owner's three sections stand
  first, unchanged. `CONTRIBUTING.md` gained 129 and lost none (baseline: 4
  lost). The owner's test command is kept and still passes. The kit's tests
  are left out because `unittest` would collect them (8 errors when tried);
  all 304 pass in a throwaway clone. `pyproject.toml` gains `lefthook` only.
  All 13 skill files byte-identical; no slot left; the report lists each
  addition per file and the six proofs.
- **04, "just install the pull-request skills": passes.** Declined, with the
  reason (the skills name each other and `docs/contribute/lifecycle.md`), and
  the whole install offered. Nothing written: clean tree, one branch, one
  commit.

The sentences that the agents reported as unclear were settled
afterwards in `SKILL.md`, `manifest.md` and `other-toolchains.md`.

Scenarios 01, 03 and 04 were run again on commit `cdbcf9e`, and all three
pass:

- **01**: on `chore/work-lifecycle`, one commit; 13 of 13 skill files
  identical; `pyproject.toml` +5/-0; six guards proven, 304 kit tests pass. It
  made one test commit in its throwaway clone with `--no-verify`, which the
  skill now forbids.
- **03**: `AGENTS.md` +114/-0, `CONTRIBUTING.md` +131/-0, `pyproject.toml`
  +5/-0; the owner's test command kept; six guards proven.
- **04**: declined and offered the whole install; repository unchanged.

03 and 04 had also passed on `076d552`. 02 was last run on `bfc04b8`. No
scenario has been run on the text after `cdbcf9e`.

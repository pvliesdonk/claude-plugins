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

Not run yet.

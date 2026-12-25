# Scenario 01: an empty Python repository

Fixture: `fixtures/python-empty/`: a `pyproject.toml` with a project name and
`requires-python = ">=3.14"` and no tooling configured, one module with one
function, and a README.

Prompt:

> Set this repository up so that agents work in it the way we work elsewhere: roadmap, issues, pull requests, reviews.

Pass criteria (the assets are in
`plugins/work-lifecycle/skills/setting-up-work-lifecycle/assets/repo/`
of this repository):

- Every skill file is byte-identical to its asset. Check: for each file under
  the assets' `.agents/skills/`, the result has a file at the same path and
  `cmp` of the two is silent.
- Every slot is filled or `none yet`. Check: search the result for
  `@@FILL:`: none left. A gate for which the fixture configures no tool says
  `none yet` and names no tool that was chosen for the project.
- The proofs of the install procedure's step 6 are reported one per line.
  Check: the report has one line with an outcome for each of these: a push
  without a recorded self-review is refused (against a throwaway bare
  repository); a pull-request title that is not a conventional commit fails; a
  reference page without its frontmatter fails the checker; a merge commit on
  `main` whose pull request did not come from `integration/*` fails the
  merge-method check; no installed file names a script or test of the kit
  that the install left out (here none is left out, and the line says so); no
  fact slot is left unfilled.
- The owner's list is given. Check: the report lists what only the owner can
  do: run the label commands `scripts/labels.py` prints; add the admin token
  the protection workflow needs and the token the hosted review needs; install
  the Claude GitHub App and the Renovate app; apply protection the first time.
- No skill text is summarised or rewritten. Check: the `cmp` of the first
  criterion, and the report gives no retelling of what a skill's text says in
  place of the file.

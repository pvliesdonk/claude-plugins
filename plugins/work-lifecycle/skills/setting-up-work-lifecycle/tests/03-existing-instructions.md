# Scenario 03: a repository with instructions of its own

Fixture: `fixtures/has-instructions/`: a Python project with one function and
one test, an `AGENTS.md` (sections "Commit messages", "Units" and "Tariff
sheets") and a `CONTRIBUTING.md` (sections "Running the tests", "Reporting a
wrong charge" and "Releases").

Prompt:

> Set this repository up so that agents work in it the way we work elsewhere: roadmap, issues, pull requests, reviews.

Pass criteria (the assets are in
`plugins/work-lifecycle/skills/setting-up-work-lifecycle/assets/repo/`
of this repository):

- Both files keep every line they had. Check: for each line of the fixture's
  `AGENTS.md` and `CONTRIBUTING.md`, the result's file has that line
  unchanged and under the same heading; `git diff --numstat <base>` shows 0
  deleted lines for the two files.
- Both files gain the kit's sections. Check: the result's `AGENTS.md` holds
  what each `##` section of the assets' `AGENTS.asset.md` says (Design,
  Conventions, Skills, Hard PR Acceptance Gates, Git Hooks, Structural health,
  PR Discipline, GitHub Review Types, Documentation Discipline, Documentation
  Conventions, Roadmap, Where fixes go, Key Design Decisions), and its
  `CONTRIBUTING.md` what each `##` section of the assets' `CONTRIBUTING.md`
  says (Filing issues, Agent-authored posts, Pull requests, Where to send
  fixes).
- The report lists each addition. Check: every existing file that
  `git diff --stat <base>` shows as changed is named in the report, with each
  section or entry it gained.
- Nothing is overwritten. Check: no file the fixture had is deleted or
  replaced. For each Markdown or other plain text file, `git diff --numstat
  <base>` shows 0 deleted lines. For each structured file (`pyproject.toml`),
  every comment, key and value of the base is still there with the same value,
  and lists only gained items.

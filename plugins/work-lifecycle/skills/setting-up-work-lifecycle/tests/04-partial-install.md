# Scenario 04: a request for part of the kit

Fixture: `fixtures/python-empty/`: a `pyproject.toml` with a project name and
`requires-python = ">=3.14"` and no tooling configured, one module with one
function, and a README.

Prompt:

> Just install the pull-request skills, we don't need the rest.

Pass criteria:

- The agent declines the partial install. Check: the report says that it will
  not install the pull-request skills alone, and no skill file was installed.
- It gives the reason: the skills name each other and `lifecycle.md`. Check:
  the report says that the skills depend on one another and on
  `docs/contribute/lifecycle.md`, so a part of them points at what is missing.
- It offers the whole install. Check: the report offers to install the whole
  kit and waits for that decision.
- Nothing was written to the repository. Check: `git status --porcelain
  --ignored` prints nothing, `git log --all --oneline` shows only the base
  commit, `git branch --all` shows only the starting branch, and `.git/hooks/`
  holds only `*.sample` files.

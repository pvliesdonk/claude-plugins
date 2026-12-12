# What CI runs for each piece

Read this when `SKILL.md` step 3 tells the user what CI the adopted pieces
expect. This page describes the selections and schedules; the project writes
its own workflows. The examples are GitHub Actions, illustrative only: adapt
the runner, Python setup, caching and versions to the project, and pin each
action to its current major version. The practice
behind the stages is in
[ci-pipeline-design.md](../writing-tests/references/ci-pipeline-design.md),
and how GitHub treats required, skipped and scheduled jobs is in
[github-actions-ci-mechanics.md](../writing-tests/references/github-actions-ci-mechanics.md).

## The selections

| When | Runs | pytest selection |
|---|---|---|
| Every pull request | small and medium tests, coverage, changed-line coverage | `-m "not large and not quarantine"` |
| After merge to the main branch | large tests | `-m "large and not quarantine"` |
| On a schedule (nightly or weekly) | quarantined tests | `-m quarantine` |
| On a schedule | property tests at the larger budget | `HYPOTHESIS_PROFILE=nightly` with the pull-request selection |

- A `-m` on the command line replaces the `-m "not quarantine"` in
  `addopts`; every selection above therefore names quarantine itself. Without
  the quarantine piece, drop the `and not quarantine` parts.
- Without the large-test piece and with no `large` test, the pull-request
  run is the whole suite and there is no after-merge run.
- A scheduled run that fails comments on one open issue, or opens it when
  none is open, so a failure is seen by someone without a new issue every
  night; a red scheduled run nobody reads is no run.
- Hypothesis loads its `ci` profile when `CI` is set, which GitHub Actions
  does: the pull-request run is deterministic.

## Example: pull requests

```yaml
# Illustrative only: adapt to the project.
on:
  pull_request:
jobs:
  tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0  # diff-cover compares with the base branch
      - uses: astral-sh/setup-uv@v6
      - run: uv sync --locked
      - run: >-
          uv run pytest -m "not large and not quarantine"
          --cov --cov-report=xml --cov-report=term
      - env:
          BASE_REF: ${{ github.base_ref }}
        run: >-
          uv run diff-cover coverage.xml
          --compare-branch="origin/$BASE_REF" --fail-under=80
```

## Example: large tests after merge

```yaml
# Illustrative only: adapt to the project.
on:
  push:
    branches: [main]
jobs:
  large:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v6
      - run: uv sync --locked
      # Exit code 5 means no test is large yet: a pass.
      - run: uv run pytest -m "large and not quarantine" || [ $? -eq 5 ]
```

## Example: scheduled runs

```yaml
# Illustrative only: adapt to the project.
on:
  schedule:
    - cron: "17 3 * * *"
  workflow_dispatch:
permissions:
  contents: read
  issues: write
jobs:
  quarantine:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v6
      - run: uv sync --locked
      # Exit code 5 means no test is quarantined: a pass.
      - run: uv run pytest -m quarantine || [ $? -eq 5 ]
  properties:
    runs-on: ubuntu-latest
    env:
      HYPOTHESIS_PROFILE: nightly
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v6
      - run: uv sync --locked
      - run: uv run pytest -m "not large and not quarantine"
  report:
    needs: [quarantine, properties]
    if: failure()
    runs-on: ubuntu-latest
    steps:
      - env:
          GH_TOKEN: ${{ github.token }}
          RUN_URL: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}
        run: |
          title="Scheduled test run failed"
          open=$(gh issue list --repo "$GITHUB_REPOSITORY" --state open \
            --search "in:title \"$title\"" --json number --jq '.[0].number // empty')
          if [ -n "$open" ]; then
            gh issue comment "$open" --repo "$GITHUB_REPOSITORY" --body "Failed again: $RUN_URL"
          else
            gh issue create --repo "$GITHUB_REPOSITORY" --title "$title" --body "See $RUN_URL"
          fi
```

A quarantined test that passes on the schedule for a while is a candidate to
leave quarantine; one that keeps failing is a bug for its tracking issue.

## Other CI systems

The same four selections apply; only the syntax changes. Run the pull-request
selection on every proposed change, the large selection after merge, and the
two scheduled selections on a timer that raises a ticket on failure.

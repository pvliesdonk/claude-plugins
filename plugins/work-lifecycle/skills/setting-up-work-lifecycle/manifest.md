# Manifest

What an install of the kit writes, file by file, and what goes in each fact
slot. `SKILL.md` beside this page has the procedure.

## Files

One line per file, under its installed path. Each group starts with the skill
the files come with and what else that skill relies on. Copy these files and
nothing else that lies in `assets/repo/`: a tool's cache directory there is
not an asset.

```text
# roadmapping (also relies on the refining skill's method and lifecycle.md, both under refining, and on the ready and refinement labels in labels.toml)
.agents/skills/roadmapping/SKILL.md
.agents/skills/roadmapping/references/gitlab.md
.agents/skills/roadmapping/references/refinement-review.md
docs/design/roadmap.md
# refining (also relies on the ready label in labels.toml)
.agents/skills/refining/SKILL.md
docs/contribute/lifecycle.md
docs/decisions/README.md
# grilling, with its copyright and licence notice
.agents/skills/grilling/SKILL.md
.agents/skills/grilling/NOTICE.md
# filing-issues
.agents/skills/filing-issues/SKILL.md
CONTRIBUTING.md
.github/ISSUE_TEMPLATE/bug-report.yml
.github/ISSUE_TEMPLATE/config.yml
.github/ISSUE_TEMPLATE/decay.yml
.github/ISSUE_TEMPLATE/feature-request.yml
.github/ISSUE_TEMPLATE/private-contact-request.yml
.github/ISSUE_TEMPLATE/question.yml
.github/ISSUE_TEMPLATE/research.yml
.github/labels.toml
scripts/labels.py
# shipping-prs (also relies on CONTRIBUTING.md and lifecycle.md)
.agents/skills/shipping-prs/SKILL.md
.github/PULL_REQUEST_TEMPLATE.md
docs/design/reference/pull-request-size.md
scripts/check_pr_title.py
# stacking-prs, with integration branches
.agents/skills/stacking-prs/SKILL.md
docs/design/reference/github-stacks.md
docs/contribute/integration-branches.md
docs/design/reference/github-integration-branches.md
.github/rulesets/protect-integration-branches.json
scripts/check_merge_method.py
# self-reviewing
.agents/skills/self-reviewing/SKILL.md
REVIEW.md
scripts/check_self_review.py
lefthook.yml
.lefthook/pre-push/self-review.sh
# researching-references
.agents/skills/researching-references/SKILL.md
.agents/skills/researching-references/reference-template.md
scripts/check_references.py
docs/design/reference/index.md
docs/design/reference/log.md
# repository-protection, with CodeQL and Renovate
.agents/skills/repository-protection/SKILL.md
.github/rulesets/protect-main.json
.github/repository-settings.json
.github/workflows/protection.yml
scripts/check_protection.py
docs/contribute/repository-protection.md
docs/design/reference/github-rulesets.md
.github/workflows/codeql.yml
.github/codeql/codeql-config.yml
renovate.json5
docs/design/reference/renovate.md
# shared: agent instructions, the design's entry page, where documents go
AGENTS.md
docs/design/architecture.md
docs/contribute/where-docs-go.md
# shared: CI, with the jobs that run the scripts and the CI Success aggregate
.github/workflows/ci.yml
# shared: the hosted review
.github/workflows/claude-code-review.yml
.github/workflows/claude.yml
docs/design/reference/claude-code-action.md
# shared: what the scripts run on
.python-version
scripts/__init__.py
# shared: the kit's tests (see "The scripts and their tests")
tests/__init__.py
tests/test_agent_instructions.py
tests/scripts/__init__.py
tests/scripts/test_check_merge_method.py
tests/scripts/test_check_pr_title.py
tests/scripts/test_check_protection.py
tests/scripts/test_check_reference_markers.py
tests/scripts/test_check_references.py
tests/scripts/test_check_self_review.py
tests/scripts/test_labels.py
```

Two names differ under `assets/repo/`, because tools act on the installed
names wherever they lie:

| Stored | Installed |
|---|---|
| `dot-github/` | `.github/` |
| `AGENTS.asset.md` | `AGENTS.md` |

This copies every file the repository does not have, and prints the ones it
does have, whose content is then added by hand. Set `skill` to this
directory and run it at the repository's root:

```bash
sed -n '/^```text$/,/^```$/p' "$skill/manifest.md" | grep '^[^#`]' | while read -r path; do
  case $path in
    .github/*) stored=dot-github/${path#.github/} ;;
    AGENTS.md) stored=AGENTS.asset.md ;;
    *) stored=$path ;;
  esac
  if [ -e "$path" ]; then echo "exists: $path"; continue; fi
  mkdir -p "$(dirname "$path")" && cp "$skill/assets/repo/$stored" "$path"
done
```

Two things are created and not copied:

- `.claude/skills/<name>` for each of the nine skills: a relative symlink to
  `../../.agents/skills/<name>`.
- `CLAUDE.md`, with exactly this text, to which a test of the kit holds it. A
  `CLAUDE.md` with other content is a conflict.

  ```markdown
  @AGENTS.md

  Project instructions live in `AGENTS.md` (domain content between its `DOMAIN-START` / `DOMAIN-END` markers). This file is only the import; put content in `AGENTS.md`.
  ```

## The scripts and their tests

The scripts need Python 3.14 or later, which `uv` provides from the copied
`.python-version`. The installer adds that file only where the repository has
none. The copied file pins Python 3.15. In a Python project it also sets the
interpreter of the project's own `uv` commands. That is a conflict where the
project's `requires-python` does not allow the pinned version, or where its CI
or another tool pins an older Python; otherwise it is no conflict, and the
report says that the project's `uv` commands now run on the pinned version. An
existing pin below 3.14 is a conflict.

The scripts were written for Ruff with `line-length = 100`, Google docstrings
and every rule selected except `COM812`, `D203` and `D213`, and in `tests/`
also `S101`, `PLR2004` and `D103`, with `CPY001` set to the two SPDX header
lines, for Python 3.14, under `mypy --strict`; the kit ships none of that
configuration. Where a linter, formatter or type checker of the repository
covers `scripts/` and `tests/`, run it on a copy of the kit's files in a
scratch clone of the repository, before presenting; findings are a conflict,
which the owner settles by excluding the kit's files from that gate or accepting
them. Keep the scripts as they are, `noqa` comments included.

Which case holds for the kit's tests depends on what the repository's own
test command runs:

| The repository | The kit's tests |
|---|---|
| runs pytest | Installed. The repository's root is on pytest's `pythonpath`; the marks `small` and `medium` are registered; `markdown-it-py>=3,<5` and `pyyaml>=6`, which the tests import, are in the development dependencies |
| has no test runner, or one that does not collect Python tests | Installed, because a reference page pins one of them. Nothing is added to the project to run them |
| runs another Python test runner, such as `unittest` discovery | Left out, because that runner would collect them and fail on `import pytest`. Delete the kit's files under `tests/` after the copy and make the edits below |

The edits, where the tests are left out:

- `docs/design/reference/github-rulesets.md`: remove the marker
  `[pins: tests/scripts/test_check_protection.py::...]`, since the checker
  fails a pin to a missing test. In the "Pinned:" line of its Scope, move the
  required check's app to what is not pinned.
- `.github/labels.toml`, `.github/workflows/protection.yml` and the docstring
  of `scripts/check_pr_title.py`: remove the clause that names a test.
- `docs/contribute/repository-protection.md`, "Requiring a check outside
  `ci.yml`": remove the clause "a test holds every required check to the
  GitHub Actions app".

This runs the kit's tests without adding anything to the project:

```bash
uv run --with pytest --with 'markdown-it-py>=3,<5' --with 'pyyaml>=6' \
  python -m pytest tests/scripts tests/test_agent_instructions.py -q \
  -W ignore::pytest.PytestUnknownMarkWarning
```

## Fact slots

A slot is written `@@FILL:<name>@@` in an asset and replaced as a whole. The
paths are those under `assets/repo/`. Write a command in backticks where the
slot stands in a Markdown file.

| Slot | In | Filled with |
|---|---|---|
| `project-name`, `project-description` | `AGENTS.asset.md` | the repository's name and one line on what it is |
| `gate-tests`, `gate-lint`, `gate-types`, `gate-coverage` | `AGENTS.asset.md`, Hard PR Acceptance Gates | the command of each gate, or `none yet` |
| `gate-all` | `AGENTS.asset.md`, Hard PR Acceptance Gates; `CONTRIBUTING.md`, Pull requests | the command that runs every gate but the slow ones of `gate-slow`; where no single command does, the slot in `AGENTS.asset.md` is `none yet`, and the one in `CONTRIBUTING.md` is "the gates listed in `AGENTS.md`" |
| `gate-slow` | `AGENTS.asset.md`, Hard PR Acceptance Gates, 7 | the command of each gate that takes too long to run before every push and that CI does not run on a pull request (browser or end-to-end tests, say), or `none yet`. Where there is one, rewrite the two cases under it for this repository: name the paths whose changes can break what the gate tests, and the paths of the part it tests itself, and, where something must not run beside it, say so in a closing sentence of item 7. Where CI runs every gate on every pull request, the slot is `none yet` and the cases stay as written |
| `audit-commands` | `AGENTS.asset.md`, Structural health | the project's complexity and dead-code commands, or `none yet` |
| `hooks-install` | `AGENTS.asset.md`, Git Hooks | the command only: `uv run lefthook install` in a Python project, `lefthook install` elsewhere. What the installer does around it is below the table |
| `coding-standards` | `CONTRIBUTING.md`, Coding standards | the linters and their settings, or `none yet` |
| `test-commands` | `CONTRIBUTING.md`, Tests | what follows "Run the suite with": the owner's test command where there is one; otherwise, where the kit's tests or their rebuilt versions are installed, the command that runs those, followed by "(the kit's tests; the project has none yet)"; where there are no tests at all, "the command that the first pull request with tests puts here (none yet)" |
| `toolchain-install-steps` | `dot-github/workflows/claude-code-review.yml`, `dot-github/workflows/claude.yml` | the steps that install what the gates in `AGENTS.md` need to run, the slow gates of `gate-slow` aside: the language's toolchain and the project's dependencies. They replace the comment line that holds the slot; when every gate says `none yet`, that line becomes `# none yet` and nothing is installed |
| `review-allowed-commands` | `dot-github/workflows/claude-code-review.yml`, `dot-github/workflows/claude.yml` | the project commands the review may run, each as `Bash(<command>:*)`, separated by commas; without any, remove the slot and the comma before it |
| `gate-allowed-commands` | `dot-github/workflows/claude.yml` | each gate command of the project, the `gate-all` command included, the slow gates of `gate-slow` aside, as `Bash(<command>)` without a wildcard, separated by commas; without any, remove the slot and the comma before it. The kit's own gates do not count: they are allowed only as part of a command that runs every gate. A command that takes an argument, such as one that runs a single test, goes in `review-allowed-commands` |
| `codeql-languages` | `dot-github/workflows/codeql.yml` | the languages to analyse, beside `actions`, each a quoted item of the list; without any, remove the item. The installer checks GitHub's CodeQL documentation for each language's build modes, and gives the matrix entry of a language that cannot use `none` its own `build-mode` instead of the fixed one |
| `compatibility-surfaces` | `dot-github/ISSUE_TEMPLATE/feature-request.yml`, Surface impact | the surfaces a change to this project can break for someone who depends on it, one option each (for example a public API, a command line, a configuration format, stored data) |
| `renovate-managers` | `renovate.json5`, `enabledManagers` | the project's package managers, each a quoted item of the list, beside `github-actions` and `custom.regex`; the installer replaces the comment line that holds the slot with these items, or removes it when there are none |
| (no marker) | `REVIEW.md` | the review rules the owner has written down as such, under a heading `## Project rules` at the end of the `DOMAIN-REVIEW` block; without any, `none yet` under that heading. Do not derive rules from other files |

The `hooks-install` slot holds the command only; `SKILL.md`, sections 5 and
7, says where lefthook itself comes from.

Where a gate slot other than `gate-slow` is `none yet`, end the numbered
list of the Gates section with these two items, so that the section names
the gates that do exist:

```markdown
8. The kit's own gates: `uv run python -m scripts.check_pr_title "<title>"`, `uv run scripts/check_references.py`, and the review the `self-reviewing` skill records.
9. A gate that says `none yet` gets its command here in the pull request that first adds the tool.
```

Where `AGENTS.md` existed, its title and description stay the owner's, and the
two `project-` slots are not used.

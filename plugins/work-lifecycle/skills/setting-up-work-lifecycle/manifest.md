# Manifest

The scripts need Python 3.14 or later, which `uv` provides from the copied
`.python-version`; the installer adds `.python-version` only where the
repository has none, and otherwise reports a pin below 3.14 as a conflict.

## Fact slots

A slot is written `@@FILL:<name>@@` in an asset and replaced as a whole. The
paths are those under `assets/repo/`. Write a command in backticks where the
slot stands in a Markdown file.

| Slot | In | Filled with |
|---|---|---|
| `project-name`, `project-description` | `AGENTS.asset.md` | the repository's name and one line on what it is |
| `gate-tests`, `gate-lint`, `gate-types`, `gate-coverage` | `AGENTS.asset.md`, Hard PR Acceptance Gates | the command of each gate, or `none yet` |
| `gate-all` | `AGENTS.asset.md`, Hard PR Acceptance Gates; `CONTRIBUTING.md`, Pull requests | the command that runs every gate; where no single command does, the slot in `AGENTS.asset.md` is `none yet`, and the one in `CONTRIBUTING.md` is "the gates listed in `AGENTS.md`" |
| `audit-commands` | `AGENTS.asset.md`, Structural health | the project's complexity and dead-code commands, or `none yet` |
| `hooks-install` | `AGENTS.asset.md`, Git Hooks | with a Python project: `lefthook` in its development dependencies and `uv run lefthook install`; without one: a `lefthook` on `PATH` (`uv tool install lefthook`, or the system's package) and `lefthook install` |
| `coding-standards` | `CONTRIBUTING.md`, Coding standards | the linters and their settings, or `none yet` |
| `test-commands` | `CONTRIBUTING.md`, Tests | how the suite is run, or `none yet` |
| `toolchain-install-steps` | `dot-github/workflows/claude-code-review.yml`, `dot-github/workflows/claude.yml` | the steps that install the project's toolchain, in place of the comment line that holds the slot; without a toolchain, remove that line and the comment above it |
| `review-allowed-commands` | `dot-github/workflows/claude-code-review.yml`, `dot-github/workflows/claude.yml` | the project commands the review may run, each as `Bash(<command>:*)`, separated by commas; without any, remove the slot and the comma before it |
| `gate-allowed-commands` | `dot-github/workflows/claude.yml` | each gate command, as `Bash(<command>)` without a wildcard, separated by commas; without any, remove the slot and the comma before it |
| `codeql-languages` | `dot-github/workflows/codeql.yml` | the languages to analyse, beside `actions`, each a quoted item of the list; without any, remove the item. The installer checks GitHub's CodeQL documentation for each language's build modes, and gives the matrix entry of a language that cannot use `none` its own `build-mode` instead of the fixed one |
| `compatibility-surfaces` | `dot-github/ISSUE_TEMPLATE/feature-request.yml`, Surface impact | the surfaces a change to this project can break for someone who depends on it, one option each (for example a public API, a command line, a configuration format, stored data) |
| `renovate-managers` | `renovate.json5`, `enabledManagers` | the project's package managers, each a quoted item of the list, beside `github-actions` and `custom.regex`; the installer replaces the comment line that holds the slot with these items, or removes it when there are none |
| (no marker) | `REVIEW.md` | the project's own review rules, added inside the `DOMAIN-REVIEW` block |

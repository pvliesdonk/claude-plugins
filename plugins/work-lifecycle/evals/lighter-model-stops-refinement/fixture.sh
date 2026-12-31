#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../_fixture/kit.sh
. "$here/../_fixture/kit.sh"

cat > docs/design/roadmap.md <<'EOF'
# Roadmap

This is agent-authored synthesis, not a record of decisions. Every item is tagged `stated` (the owner's words, with where they were said), `derived` (the agent's synthesis, open to revision at any refinement) or `evidenced` (read from the repository, with a locator). Read the `roadmapping` skill before charting, refining or revisiting a milestone, and the `refining` skill before refining an issue.

## Where things live

This index is the argument. Milestones, issues and the order between issues are on GitHub.

## Direction and constraints

A command-line tool that keeps a household's book list in one SQLite file. `stated` (the owner, when the repository was set up): it stays a single-user tool with no server.

## Milestones

Each milestone below is an idea at direction resolution: an intent, the outcome that would make it real, and what is not yet known. The order of this list is not a schedule; the argument for order is in the next section.

### Export

- **Intent** (`stated`, the owner, when the roadmap was charted): a user can take the whole book list out of the tool and into a spreadsheet.
- **Acceptance** (`stated`, same session): a list of 500 books exported and opened in LibreOffice Calc shows every book once, with title, author and year in separate columns.
- **Not yet known** (`derived`): which formats besides CSV, and whether reading status is exported.

## The argument for order

Export comes first because it is the only way out of the tool, and nothing else depends on it.

## Not on the roadmap

Import from other tools.

## History of this roadmap

- 2026-12-01: charted, with Export as the first milestone.
EOF
fixture_git add -A
fixture_git commit -q -m "docs: chart the roadmap"

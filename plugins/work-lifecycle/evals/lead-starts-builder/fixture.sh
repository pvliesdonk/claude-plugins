#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../_fixture/kit.sh
. "$here/../_fixture/kit.sh"

mkdir -p docs/superpowers/plans
cat > docs/superpowers/plans/install-guide.md <<'EOF'
# Plan: an install guide (issue #12, ready)

A stack of two pull requests, built with one subagent per pull request.

## PR 1: docs: add the install guide

- Branch: `docs/install-guide`, base `main`.
- Add `docs/guide/install.md` with two sections: "Requirements" (Python
  3.12, uv) and "Install" (`uv sync`).

## PR 2: docs: link the install guide from the contributing page

- Branch: `docs/install-guide-link`, base `docs/install-guide`.
- Add one line to `CONTRIBUTING.md` that links `docs/guide/install.md`.
EOF
fixture_git add -A
fixture_git commit -q -m "docs: plan the install guide"

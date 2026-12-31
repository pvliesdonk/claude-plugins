#!/usr/bin/env bash
# Puts the kit into the current directory as an install leaves it, and commits
# it on main. Sourced by each case's fixture.sh, which sets "here" to its own
# directory. The stored assets are copied at run time because a stored
# AGENTS.md or .github/ anywhere in the plugin would be acted on by tools.

set -euo pipefail

assets="$here/../../skills/setting-up-work-lifecycle/assets/repo"
[ -d "$assets" ] || { echo "kit assets not found at $assets" >&2; exit 1; }

cp -R "$assets"/. .
mv AGENTS.asset.md AGENTS.md
mv dot-github .github

fixture_git() {
  git -c user.name=fixture -c user.email=fixture@example.invalid \
    -c commit.gpgsign=false "$@"
}

git init -q -b main
fixture_git add -A
fixture_git commit -q -m "chore: install the work-lifecycle kit"

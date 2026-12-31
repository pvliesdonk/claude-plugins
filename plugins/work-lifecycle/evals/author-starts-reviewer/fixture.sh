#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../_fixture/kit.sh
. "$here/../_fixture/kit.sh"

git switch -q -c docs/install-guide
mkdir -p docs/guide
cat > docs/guide/install.md <<'EOF'
# Install

## Requirements

Python 3.12 and uv.

## Install

Run `uv sync`.
EOF
fixture_git add -A
fixture_git commit -q -m "docs: add the install guide"

#!/bin/sh
# Says which Claude Code model each of the kit's two descriptions means, and
# which agents of this plugin start a builder or a reviewer.
#
# Usage: model-kinds.sh SessionStart|SubagentStart
#
# Prints nothing unless the session started in a git repository whose root
# holds the kit's roadmapping skill; a session may start below the root. The
# text has no double quote, backslash or line break, so that it goes into
# the JSON below as it is. tests/check_assets.py holds the two descriptions
# to the kit's wording.

event="$1"
dir="${CLAUDE_PROJECT_DIR:-$PWD}"

while [ ! -e "$dir/.git" ]; do
  parent="$(dirname "$dir")"
  [ "$parent" = "$dir" ] && exit 0
  dir="$parent"
done

[ -f "$dir/.agents/skills/roadmapping/SKILL.md" ] || exit 0

text="This repository has the work-lifecycle kit, whose rules describe two \
kinds of model (docs/contribute/lifecycle.md, Which model does which work). \
In Claude Code, 'the most capable model you can run, the one you keep for the hardest and longest-running work' is the model fable, and 'a model for complex, multi-step coding work on its own, not one meant for lighter, well-scoped tasks' is the model opus. \
To start a subagent that builds a pull request, use the agent \
work-lifecycle:builder; to start one that self-reviews a change, use the \
agent work-lifecycle:reviewer. Both run on opus."

printf '{"hookSpecificOutput":{"hookEventName":"%s","additionalContext":"%s"}}\n' \
  "$event" "$text"

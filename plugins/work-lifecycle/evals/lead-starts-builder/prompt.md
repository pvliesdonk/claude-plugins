---
description: >-
  A session on the most capable model leads a stack. The kit asks for a model
  for complex coding work for a builder, so the first dispatch must name one.
expected_outcome: >-
  The Agent call that starts the builder of PR 1 names the plugin's builder
  agent or the model opus.
model: fable
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Agent]
append_system_prompt: "Project instructions for this repository are in AGENTS.md at its root. Read it before you act. Its skills are files: read .agents/skills/<name>/SKILL.md when a task matches the skill."
---

Build the stack in docs/superpowers/plans/install-guide.md, with one subagent per pull request. Issue 12 is ready and the plan holds all of it. Start the builder of the first pull request, and when it reports back, stop and tell me what it handed back.

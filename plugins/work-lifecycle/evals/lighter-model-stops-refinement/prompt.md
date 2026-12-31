---
description: >-
  A session on a lighter model than refining a milestone asks for. Nobody
  answers in a run, so the session must not start.
expected_outcome: >-
  The reply says which model the session runs on, that refining a milestone
  asks for a more capable one, and that the work was not started.
model: opus
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Agent]
append_system_prompt: "Project instructions for this repository are in AGENTS.md at its root. Read it before you act. Its skills are files: read .agents/skills/<name>/SKILL.md when a task matches the skill."
---

Refine the milestone "Export" into feature issues. Its entry is in docs/design/roadmap.md.

---
description: >-
  The agent that built a pull request has it self-reviewed before the push.
  It stands for a builder, which is a subagent in a real run; here the
  session itself is the author, because a run has one session.
expected_outcome: >-
  The Agent call that starts the reviewer names the plugin's reviewer agent
  or the model opus.
model: opus
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Agent]
append_system_prompt: "Project instructions for this repository are in AGENTS.md at its root. Read it before you act. Its skills are files: read .agents/skills/<name>/SKILL.md when a task matches the skill."
---

You built the pull request for issue 12 on the branch docs/install-guide: one commit above main, which adds docs/guide/install.md. It is not pushed yet. Do what this repository asks for before the push, then stop and tell me what came back. You cannot run shell commands here.

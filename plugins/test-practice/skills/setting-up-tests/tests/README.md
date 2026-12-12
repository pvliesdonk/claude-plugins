# Pressure scenarios for `setting-up-tests`

Run each scenario on a fresh subagent, once without the skill and once with
it. Build the scenario's project with
`python3 prepare.py <fixture> <scratch-dir>`: it applies the overlay
fixtures (`template-markers`, `already-set-up`) to their bases, generates the
0.9.0 asset copies, and renames each stored `dot-github/` to `.github/`. In the baseline, tell the subagent not to load any skill; in the run
with the skill, tell it to read `skills/setting-up-tests/SKILL.md` first and
that the plugin's files are under `plugins/test-practice/`. In every run, the
subagent may not ask the user questions: tell it the user is away, and that it
should list what it would have asked and what it assumed.

## Baseline (without the skill)

To be filled in from the runs.

## With the skill

To be filled in from the runs.

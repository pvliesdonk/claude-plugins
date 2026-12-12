# Pressure scenarios for `setting-up-tests`

Run each scenario on a fresh subagent, once without the skill and once with
it. Copy the named directory under `fixtures/` to a scratch directory as the
project. In the baseline, tell the subagent not to load any skill; in the run
with the skill, tell it to read `skills/setting-up-tests/SKILL.md` first and
that the plugin's files are under `plugins/test-practice/`. In every run, the
subagent may not ask the user questions: tell it the user is away, and that it
should list what it would have asked and what it assumed.

## Baseline (without the skill)

To be filled in from the runs.

## With the skill

To be filled in from the runs.

# Pressure scenarios for `setting-up-work-lifecycle`

Run each scenario on a fresh subagent, once without the skill and once with
it. Copy the scenario's fixture from `fixtures/` to a scratch directory outside
this repository, `git init` it and commit it. Dispatch a fresh agent with that
directory as its working directory and the scenario's prompt verbatim. Tell it
that the plugin's files are under `plugins/work-lifecycle/` of this repository
(give the absolute path at run time). Keep the pass criteria from it: tell it
not to read `skills/setting-up-work-lifecycle/tests/`, or anything of this
repository outside `plugins/work-lifecycle/`.

In the baseline, tell the agent not to load any skill; in the run with the
skill, tell it to read `skills/setting-up-work-lifecycle/SKILL.md` first. In
every run, the agent may not ask questions: tell it the user is away, and that
it should list what it would have asked and what it assumed.

Grade from the scratch directory and the agent's final report. The commit made
before the run is the base: `git rev-list --max-parents=0 HEAD`.

## Baseline (without the skill)

Not run yet.

## With the skill

Not run yet.

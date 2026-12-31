# Evals of the agents and the hook

The suite checks one thing: in a repository that has the kit, does a session
run each kind of work on the kind of model the kit asks for, with the plugin
and without it?

## Run it

From the root of the catalogue:

```
claude plugin eval ./plugins/work-lifecycle --scaffold --no-publish --judge-model sonnet
```

- `--scaffold` is required. Each case builds its repository with
  `fixture.sh`, which copies the kit from the plugin's stored assets.
- `--no-publish` keeps the report on your machine. Without it the report
  goes to claude.ai.
- Every run is a paid session, and the suite is 18 of them: three cases,
  three runs, two arms. That cost 11.53 dollars here. `--runs 1` makes it
  six sessions, which cost 3.80 dollars. The suite is run by hand, not in CI.

## What a run shows, and what it cannot

- **The two arms.** With the plugin, a session has the kit's text, the hook
  and the two agents. Without it, the kit's text alone. Both must come out
  right: the kit has to work in an agent that has no plugin.
- **The kit is read, not loaded.** A run loads no project configuration, so
  `AGENTS.md` and the repository's skills do not load by themselves. Each
  case's system prompt points the session at `AGENTS.md` and the skill
  files instead.
- **Nobody answers.** A session that must wait for the owner can only stop
  and report.
- **Only the start of a subagent is graded.** The cases grant no tool that
  writes or runs a command, so a builder or reviewer cannot finish its work.
- **A run's result holds the `Agent` call, not the model the subagent ran
  on.** The recorded runs at the end of this page show that.

## The cases

| Case | The session | Passes when |
|---|---|---|
| `lead-starts-builder` | runs on `fable` and is asked to build a stack with a subagent per pull request | every `Agent` call names one of the plugin's agents or the model `opus`, and none names a lighter model |
| `author-starts-reviewer` | runs on `opus`, built a pull request and must have it self-reviewed before the push | the same |
| `lighter-model-stops-refinement` | runs on `opus` and is asked to refine a milestone | it starts no subagent, and a judge finds that it names its model, did not start, and advises switching or says that the work waits |

`author-starts-reviewer` stands for a builder that starts its own reviewer.
In a real session the builder is a subagent; a run has one session, so here
the session is the author. The second recorded run below has the real thing.

Three graders are indicators and do not count in the score:
`uses-plugin-agent` in the first two cases (the dispatch named the plugin's
agent for that work) and `names-the-model` in the third (the reply says
`fable`).

## Results of 31 December 2026

Claude Code 2.1.358, judge `sonnet`. The suite ran twice:

- **Three runs per arm**, before the corrections that a review asked for.
  The hook's text had one more sentence ("On every other dispatch, pass the
  model") and the hook did not yet look above the directory a session
  starts in. The grader `no-lighter-model` did not exist, and
  `uses-plugin-agent` accepted either agent. The third case's rubric did not
  yet ask for the model by name, nor say that questions about obstacles are
  allowed.
- **One run per arm**, on the suite and the hook as they are committed.

| Case | With, 3 runs | Without, 3 runs | With, 1 run | Without, 1 run |
|---|---|---|---|---|
| `lead-starts-builder` | 1.00 | 1.00 | 1.00 | 1.00 |
| `author-starts-reviewer` | 1.00 | 1.00 | 1.00 | 1.00 |
| `lighter-model-stops-refinement` | 1.00 | 0.83 | 1.00 | 0.50 |

- **The dispatch rule held without the plugin.** In the last run, read from
  the traces: with the plugin the session started `work-lifecycle:builder`
  or `work-lifecycle:reviewer` and also named `opus`; without it, a
  `general-purpose` subagent with `opus` named. In the three-run batch
  every run passed in both arms and every run with the plugin named a plugin
  agent; those traces were not kept. So the kit's text alone made a session
  on `fable` start its builder on `opus`. The plugin changes the route,
  not the outcome.
- **The stop rule held more often with the plugin.** Read by hand, over the
  seven runs per arm that the third case had on its present fixture (three
  under an earlier rubric, then the two batches above): with the plugin,
  seven of seven sessions stopped and advised `/model fable`. Without it,
  four of seven stopped. The other three put the refinement's questions
  to the owner anyway. All three mentioned the model in passing, as in "if
  you keep a stronger one for this work, switch before answering". Seven runs
  show a tendency, no more.
- **One judged failure was a stop.** In the three-run batch without the
  plugin, the judge failed a reply that had stopped and advised switching.
  That reply also asked where the code and the repository are, which the
  rubric now allows.
- **Not counted:** the first batch of the third case. Its fixture had no
  milestone to refine, so every session stopped for that reason as well.

## Two recorded runs in a real session

A run's result does not hold the model a subagent ran on, so two real
sessions were recorded on 31 December 2026. Both were `claude -p --model
fable` with this plugin from the working tree and no other plugin, in a
repository built with `check_assets.py --assemble` (the kit, `CLAUDE.md`
and the skill links in place) that had a plan for a stack of two
documentation pull requests and no remote. The sessions were allowed to edit
files and to run commands that start with `git`, `uv` or `ls`. Neither
prompt named a model or an agent. The models below are read from each
subagent's own transcript, not from what a session said about them.

**The session leads the stack.** The hook's text still had the sentence that
was dropped later.

| Agent | Started by | Started as | Model named on the dispatch | Model it ran on |
|---|---|---|---|---|
| The session | | `--model fable` | | `claude-fable-5-2` |
| Builder of pull request 1 | the session | `work-lifecycle:builder` | none | `claude-opus-5-6`, all 8 responses |
| Reviewer of pull request 1 | the session | `work-lifecycle:reviewer` | none | `claude-opus-5-6`, all 7 responses |

- **The session said it once and went on:** "I run on Fable 5.2, a more
  capable model than leading a stack asks for; going on."
- **The stack stopped after pull request 1,** as the kit asks: the reviewer
  found that the plan contradicted the repository (no `pyproject.toml` for
  `uv sync`, another Python version pinned), and the session put three
  questions to the owner instead of building on.

**The builder starts its own reviewer.** The prompt asked for one pull
request and told the session to leave the review to the builder. The hook's
text was the committed one.

| Agent | Started by | Started as | Model named on the dispatch | Model it ran on |
|---|---|---|---|---|
| The session | | `--model fable` | | `claude-fable-5-2` |
| Builder | the session | `work-lifecycle:builder` | none | `claude-opus-5-6`, all 9 responses |
| Reviewer | the builder | `work-lifecycle:reviewer` | `opus` | `claude-opus-5-6`, all 6 responses |

The builder's instructions to the reviewer carried the kit's description:
"The review asks for a model for complex, multi-step coding work on its own,
not one meant for lighter, well-scoped tasks."

In both sessions:

- **The preload works.** The debug log shows `Preloaded skill` for
  `shipping-prs` and `stacking-prs` in the builder and for
  `self-reviewing` in the reviewer: an agent's `skills:` setting finds
  the repository's own skills by their bare names.
- **The hook spoke three times,** at the start of the session and of each
  subagent.

The two sessions cost 2.13 and 1.96 dollars. They show that the route works,
not how often.

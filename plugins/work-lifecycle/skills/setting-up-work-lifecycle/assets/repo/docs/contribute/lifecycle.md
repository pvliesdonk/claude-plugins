---
description: "The states a milestone, an issue and a pull request go through, how each is recognised, when an issue is ready to build, and which kind of model each kind of work asks for."
kind: reference
---

# The lifecycle of work

This page says what the states are and how to recognise them. The skills say
how to move work from one to the next. Its last section says which kind of
model each kind of work asks for.

## Milestone

A milestone is an epic. There is no separate epic object.

| State | How it is recognised | Moves on when | Who | Skill |
|---|---|---|---|---|
| Charted | Its refinement issue is open | Its features cover the acceptance, and every major question that can be answered now has been | Agent, with the owner's answers | `roadmapping`, "Refining a milestone" |
| Refined | It is open, its refinement issue is closed, and no other one is open | Its acceptance is met | Owner closes it | `roadmapping`, "Revisiting" |
| Closed | Closed on GitHub | | | |

- Refining again opens a new refinement issue, which puts the milestone back
  in Charted.
- Feature issues filed early do not make a milestone refined.
- A milestone that never had a refinement issue counts as Charted. The agent
  that finds it files the missing issue.

## Issue

This covers every issue that changes the repository's behaviour or structure:
a feature, a bug or decay.

| State | How it is recognised | Moves on when | Who | Skill |
|---|---|---|---|---|
| Filed | Open, without the label `ready` | It meets the definition of ready | Agent labels it | `refining` |
| Ready | Labelled `ready` | A pull request closes or refers to it | Agent | `shipping-prs` |
| In progress | An open pull request closes or refers to it | The pull request that closes it merges into `main` | Owner merges | |
| Done | Closed as completed | | | |

- **Blocked is not a state.** GitHub's issue dependencies hold it. A `ready`
  issue can start when every blocker is closed, or is settled lower in the
  same stack, or merged into the integration branch the work belongs to. With
  one subagent per pull request, the pull request directly below need only be
  self-reviewed and pushed (the `stacking-prs` skill, step 2).
- **On an integration branch an issue stays in progress** after the pull
  request that completes it merges there. The branch's final pull request
  lists it too, and the issue is done once that one merges into `main`.
- **A major question that surfaces later takes `ready` off.** The agent writes
  the question on the issue and brings it to the owner.
- **An issue only the owner can do**, such as a check on their own phone, says
  so in its body and never gets `ready`.
- **Bugs and decay need no milestone.** They get one only when a milestone's
  acceptance depends on them. The definition of ready is the same.

## Research and refinement issues

These are open, then closed. They never get `ready`, and can start as soon as
nothing blocks them, also when their answer ships as a pull request. The
`roadmapping` skill says when each is done.

## Pull request

| State | How it is recognised | Moves on when | Who | Skill |
|---|---|---|---|---|
| Draft | GitHub's draft | The agent has finished: self-reviewed, pushed, CI green, title and body complete | Agent marks it ready for review | `shipping-prs` |
| In review | Not a draft | It is settled | Agent | `shipping-prs` |
| Settled | The hosted review has come, every finding of it but the nits is fixed or answered, and CI is green on the latest commit | It is merged | Owner into `main`, agent into an `integration/` branch | [integration branches](integration-branches.md), step 3 |

- **A pull request from an `integration/` or `sync/` branch gets no hosted
  review.** It is settled on green CI and on the self-review, and for the
  final one the slow-gate run, that
  [integration branches](integration-branches.md) describes for it.
- **When the hosted review never comes**, because its run failed or the pull
  request changes the review workflow, green CI settles it (the `shipping-prs`
  skill, step 6), and the owner merges it, also into an integration branch.
- **A stack is settled** when every pull request in it is settled and GitHub
  lists them as one stack.
- **A self-review that does not converge** leaves the pull request a draft, or
  unopened. The agent hands the remaining findings to the owner, as the
  `self-reviewing` skill says, and starts no pull request above it.
- **A change that no other agent could review** stays unpushed until the
  owner has it reviewed.
- **When `main` moves, a settled pull request stays settled**, and merges as it
  is. Only a conflict with `main`, or a stack GitHub refuses to merge until it
  is rebased, needs an update, once, just before the merge: by the owner
  with GitHub's "Rebase Stack" button, or by the agent, when asked or when it
  merges into an integration branch itself. A clean
  rebase needs green CI and, when the agent pushes it, a new self-review
  record, but no new hosted review.
  [Integration branches](integration-branches.md), step 4, says when such a
  branch takes `main` in.

An issue is `ready`; a pull request is "ready for review". These are different
things.

## Definition of ready

An issue is `ready` when:

1. It holds one feature or problem, with an outcome someone can check.
2. Every major question is answered, not only asked.
3. The facts it relies on have been looked up.
4. Smaller choices are listed as left to the implementer.
5. Its blockers are recorded. They need not be closed.

**A question is major** when its answer changes what a user sees or does, what
is stored, the API, a trust boundary, or the scope. The exact threshold
matters less than that someone thought about it; no refinement removes every
risk.

**The agent applies the label.** If it asked the owner anything, it first gets
their confirmation that the understanding is shared. If no major question was
open, it labels the issue and says so.

**Depth follows distance.** An item far in the future is filed with its open
questions and without `ready`. An item that is simple to finish now is
finished now.

## Which model does which work

| Work | Skill | Kind of model |
|---|---|---|
| Charting or revisiting the roadmap, refining a milestone | `roadmapping` | The most capable model you can run, the one you keep for the hardest and longest-running work |
| Getting one issue ready, outside a milestone's refinement | `refining` | A model for complex, multi-step coding work on its own, not one meant for lighter, well-scoped tasks |
| Leading work that spans pull requests, alone or with a subagent per pull request | `stacking-prs`, for a stack | The same |
| Working an issue | `shipping-prs` | The same |
| Self-review | `self-reviewing` | The same, whoever starts the reviewer |

- **On a lighter model than the work asks for,** stop before you start and
  say which model you run on:
  - **The owner can answer:** advise switching, and wait. Only the owner may
    tell you to go on.
  - **An agent started you:** hand the work back unstarted. That agent starts
    it again on a model of the right kind, or asks the owner. When the owner
    tells that agent to go on, it quotes the answer in your instructions, and
    the answer counts as the owner's.
  - **Nobody can answer:** do not start, and report that the work waits for
    such a model.
- **On a more capable model than the work asks for,** say so once and go on.
- **When you start a subagent,** say in its instructions what kind of model
  its work asks for, and name a model of that kind on the dispatch, so that
  the subagent inherits none. Where your agent cannot name a model on a
  dispatch, start the subagent only when the model it would inherit, as a
  rule your own, is of that kind or more capable; otherwise do not start it,
  and report that the work waits for such a model.
- **Start a self-review on its kind of model, never a lighter one,** whether
  you wrote the change, started the agent that wrote it, or hand one charter
  of the review to a subagent.
- **Inside the work on one issue,** the skill that plans and builds it may
  give parts to a lighter model, the self-review excepted.

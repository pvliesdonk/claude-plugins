---
name: refining
description: 'Get a filed issue ready to build. Use this when asked to refine an issue, to judge whether an issue is ready, to settle what a feature must do before work on it starts, or to put an issue''s open questions to the owner. To turn a milestone into feature issues, use the roadmapping skill instead.'
---

# Refining

This skill gets one filed issue ready: the one that comes up next, or one
the owner names. The states, the definition of ready and what makes a
question major are in `docs/contribute/lifecycle.md`; the roadmap's model and
its stop rules are in the `roadmapping` skill ("The model", "Stop rules").
Read both first. Turning a whole milestone into feature issues is that
skill's "Refining a milestone", which uses the method and the recording
rules below.

## The kind of model to run on

Getting one issue ready, outside a milestone's refinement, asks for a model
for complex, multi-step coding work on its own, not one meant for lighter,
well-scoped tasks. On a lighter one, stop before you start, say which model
you run on and advise switching; on a more capable one, say so once and go
on. Whom to tell, and who may tell you to go on:
`docs/contribute/lifecycle.md`, "Which model does which work".

## The method

1. **Read the issue.**
2. **Look up the facts before you ask.** The evidence rule in `roadmapping`
   defers research while charting; refining is when it is done. A fact too
   big to look up now becomes a research issue.
3. **Put every major question to the owner** with the `grilling` skill.
   Without a major question, skip this step.
4. **Record the answers** as below.
5. **Label the issue `ready`** when it meets the definition of ready, and tell
   the owner. Otherwise its open questions stay on it, without the label.

## Recording answers

The body of the issue is the current truth. Correct whatever the answers
contradict, and keep three sections:

- **Decisions:** only what the owner answered or confirmed. Open each entry
  with the date and "the owner", and quote the owner where an answer changed
  your proposal. An entry without that opening is a proposal, not a decision.
- **Left to the implementer:** the smaller choices, with your proposal if you
  have one.
- **Open questions:** what still keeps the issue from `ready`.

Answers too long for an issue go on a page in `docs/superpowers/specs/`,
linked under Decisions. A decision that is
costly to reverse goes to `docs/decisions/`, under its own rules.

What stands under Decisions as the owner's dated answer, on a `ready` issue,
is the owner's decision, so do not ask it again. When a major question
surfaces after the label, also halfway through the work, take `ready` off,
write the question under Open questions, and ask the owner before you build
on an answer.

## Handing off

When an issue is `ready`, this skill is finished with it. Building it starts
with the `shipping-prs` skill, and with `superpowers:writing-plans` when that
is installed and the change needs a plan. `superpowers:brainstorming` is
optional and short: it starts from the recorded decisions and reopens none.
Do not try to be the whole methodology.

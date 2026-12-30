# Contributing

These rules govern every issue and pull request, and where each kind of fix
goes. File issues with the `filing-issues` skill and open pull requests with
the `shipping-prs` skill; where a skill and this file disagree, this file wins.

## Filing issues

File every issue with a form from `.github/ISSUE_TEMPLATE/`, except a
milestone's refinement issue, which has none. Before filing,
search the target repo's issues, open **and** closed, for the same
observation; if it is on file, comment there instead.

### Observation, not work order

Describe what you observed: the concrete behaviour, the exact error text or
trace, where it occurred, and the version or commit you checked. Leave out
diagnosis, architecture proposals and implementation steps. This governs
filing; refinement later adds the owner's decisions to the issue.

### The uncertainty rule

Mark every cause statement `[verified: how]` or `[unverified]`. When the
cause is unverified, include this sentence:

> I have not verified the cause.

### One issue, one observed problem

Open a separate issue for a second suspected problem. If it may share a code
path, add one line under Open Questions:
`[unverified]: <suspected problem> may share this code path`.

### Remove before posting

| What you wrote | What to do instead |
|----------------|-------------------|
| "Root cause is X; fix by doing Y" | Cause: `[unverified]` + observed behaviour only |
| Any sentence starting with "Fix by", "We should", "Refactor", "Add a", "The solution is" | Delete the sentence |
| "Import is probably similarly broken" | One Open Questions line: `[unverified]: import may share this path` |
| A cause asserted without a `[verified]` or `[unverified]` marker | Add the marker; add "I have not verified the cause" if unverified |
| An "Additional context" section that introduces new problems | Open a separate issue |
| Implementation steps (a numbered list of code changes) | Remove entirely |

### Milestones and the roadmap

A **milestone** is an epic: an idea with an acceptance outcome, refined
into feature issues by its issue labelled `refinement`. Work that changes
the project's behaviour or structure (a feature, a bug or decay) starts only
from an issue labelled `ready`. The states and the definition of ready:
[`docs/contribute/lifecycle.md`](docs/contribute/lifecycle.md). Before
charting or revisiting a milestone, or `docs/design/roadmap.md`, read the
`roadmapping` skill; before refining a milestone or an issue, the `refining`
skill.

## Agent-authored posts

These rules cover everything an agent posts through a human's credentials:
issue bodies and comments, PR descriptions and comments, review summaries
and inline replies.

**Writing.** End every such post with this footer. Keep its first words
exactly as shown, because later readers grep for them, and name the product
you actually are, never another one:

```markdown
---
_Agent-authored: written by [Claude Code](https://claude.ai/code) under
this account's credentials. Analysis and proposal, not a decision by the
account holder._
```

Write as a proposer; the account holder decides in a reply. When the post is
the account holder's words dictated verbatim, keep the footer and say so.
Commits keep their `Co-Authored-By:` trailer instead.

**Reading.** Before treating a post under a human's name as their decision,
check it for the `Agent-authored:` marker, since it may be an earlier
session's output, including yours. Treat a marked post as a proposal until a
human's reply adopts it. One exception: what stands under Decisions as the
owner's dated answer, on an issue labelled `ready`, is the account holder's
decision, recorded for them.

## Pull requests

Follow `AGENTS.md` for issue linking ("PR Discipline") and for the gates and
the self-review each push needs ("Hard PR Acceptance Gates"), and fill every section of
`.github/PULL_REQUEST_TEMPLATE.md`. Squash-merge every PR, except an
integration branch's final one and a `sync/` one that brings `main` into such
a branch, which take a merge commit
(`docs/contribute/integration-branches.md`). Work on one pull request of your
own at a time, or on a stack of dependent ones, so that you can still answer
its review; `AGENTS.md`, PR Discipline, says when work goes on an integration
branch. A pull request need not be up to date with `main` to merge, only free of
conflicts with it.

### What a contribution needs to be accepted

- It closes or references an issue, unless it is a typo fix or a
  Renovate update.
- It is one behaviour, sized as the `shipping-prs` skill, "Size the change before coding", says.
- It passes @@FILL:gate-all@@, the same gates CI runs.
- It updates the documentation it touches in the same pull request
  (`AGENTS.md`, "Documentation Discipline"); where documentation goes:
  [`docs/contribute/where-docs-go.md`](docs/contribute/where-docs-go.md).
- It conforms to `docs/design/` (entry point `architecture.md`), or changes
  it in the same pull request, and it describes there what it builds
  (`AGENTS.md`, Design).

### Coding standards

- @@FILL:coding-standards@@
- Silence a finding only on the one line or file that needs it, with the
  reason beside it.

### Tests

- A pull request that adds or changes behaviour adds or changes tests in the
  automated test suite under `tests/` that fail if that
  behaviour breaks.
- A bug fix adds a regression test that fails without the fix.
- A test found flaky gets a bug issue.
- Run the suite with @@FILL:test-commands@@.

## Where to send fixes

- **Anything in this repository**, including files that came from the
  work-lifecycle plugin (`AGENTS.md`, `REVIEW.md`, this file, the issue
  forms, the pull-request template, the skills): open a PR here. No fix needs
  to go to the plugin.
- **The `grilling` skill** is the exception: an exact copy from
  [mattpocock/skills](https://github.com/mattpocock/skills), whose source
  commit the `NOTICE.md` beside it records. A fix to its text goes there; what this
  repository adds to it goes in the `refining` skill.

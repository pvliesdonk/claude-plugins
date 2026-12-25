# github-issues

Two disciplines for GitHub and GitLab issues, one for each half of an issue's
life: writing one that does not yet exist, and classifying the ones that already do.
The plugin keeps its original name so existing installs and `github-issues:*`
references keep working; GitLab, hosted or self-managed, is covered by the same skills.

Both exist for the same reason. An agent handed an issue will reach past what
it observed — asserting a cause it never verified, a priority it inferred from
a title, a release commitment nobody made. The failure is invisible in the
output: an unverified claim reads exactly like a verified one, and whoever
picks the issue up inherits a false floor of confidence.

## Install

```
/plugin marketplace add pvliesdonk/claude-plugins
/plugin install github-issues
```

## The two skills

| Skill | Use when | Refuses to |
| --- | --- | --- |
| `writing-issues` | you are writing prose *about* a change — the issue that opens the work, or the PR description that closes it | assert a cause you did not verify, claim a check you did not run, or describe a diff other than the one you have |
| `triaging-issues` | the issue exists — labels, priority, milestone, a backlog sweep, or a label set gone to seed | derive priorities from titles, redesign the taxonomy mid-sweep, or delete a label without counting what it strips |

They are deliberately separate. Writing is about a body you are composing;
triage is about a scheme you are classifying into. The one place they meet is
`.github/ISSUE_TEMPLATE/` — and even there they read it for different things:
writing wants the form's fields, triage wants its label vocabulary.

## writing-issues

Covers both documents written around a change, at opposite ends of the work.

**Issues.** The rule is **observation, not work order.** The body records what
was seen; it does not diagnose, design, or prescribe. Every cause statement
carries `[verified: how]` or `[unverified]`, and an unverified cause requires
the sentence "I have not verified the cause" — so the reader inherits the doubt
rather than a confident-sounding guess. One issue per observed problem, and the
repo's own form is filled rather than replaced.

**Pull request descriptions.** Written for one reader: whoever decides whether
to trust the diff. A description carries what the diff cannot — *git history
shows how a change was made and never how it wasn't*, so the rejected
alternative, the deferred scope and the part you are least sure of exist
nowhere else.

Its first rule is that the description matches **the diff that exists**. If the
diff contains something you no longer think should ship, change the diff rather
than describing it away — a "deliberately does not do" entry naming something
the diff *does* is the most dangerous sentence a PR body can carry, because it
reads as scrupulous honesty and quietly discredits every other claim beside it.

Then a five-part shape (what changes, why this way including what you rejected,
where to look first, what it deliberately does not do with real issue numbers,
and what you actually ran), plus verification-is-a-report, annotate-the-diff,
and the size limits past which review quality collapses.

## triaging-issues

The rule is **classify within the scheme, don't redesign it.** Triage answers
four questions — what kind, whose area, how urgent, and when — and a
triaged issue carries exactly one type label, zero or more area labels, one
priority or none deliberately, and zero or more status labels.

Load-bearing distinctions it holds:

- **Establish what a milestone means here before touching one.** Under the
  release-payload convention it is a shipping commitment, often gating "safe to
  cut a release", and absence of one is the backlog. Under the epic convention
  (the `roadmapping` skill that `work-lifecycle` installs) it is a body of
  intent being refined, and stripping it as speculative destroys the roadmap.
  The skill names both and refuses to guess.
- **Close on a reason, never on age.** Staleness is a signal to look.
- **Renaming preserves assignments; deleting strips the label off closed
  issues too.** Retire in place instead.
- **Bot- and form-owned labels have an emitter.** Rename one without changing
  its config and you end up with both.

Work splits into what an agent may apply directly (three label operations,
exhaustively listed) and what it must propose and wait on (priority,
milestones, closes, and any change to the label set itself).

`skills/triaging-issues/mechanics.md` carries verified commands for all three
tool paths — `gh`, `gh api`, and the GitHub MCP server — with a capability
matrix, because none of the three can do everything:

- there is no `gh milestone` command at all; milestones need `gh api`
- `gh label list` and `gh issue list` both default to `--limit 30`, and labels
  sort by creation date, so the bare command hides the newest labels
- in the API and MCP paths, `labels` **replaces** the whole set rather than
  appending, and `milestone` takes a number where `gh` takes a title

## GitLab

Both skills start by reading `git remote get-url origin`. The disciplines are the same
on either forge; the mechanics are not, and on GitLab the instance itself matters:
`skills/triaging-issues/mechanics-gitlab.md` first reads the instance version,
edition and licence tier, because those decide which features exist. What differs:

- **Scoped labels** (`priority::high`) are mutually exclusive on Premium and
  Ultimate, enforced by silently removing the sibling. Adding one is a change, not an
  add. On Free they are just names.
- **A label name that does not exist is created** by `glab issue update --label` and
  the API's `add_labels`. A typo during a sweep is a taxonomy change.
- **Group labels and group milestones** are shared by every project under the
  group, so their blast radius is the group.
- **Templates are Markdown, may be inherited** from the group or instance, and can be
  set as a default in project settings. None of that is visible to `ls`; the
  templates API lists them all.
- **No close reason exists.** The closing comment is the only record of why;
  duplicates use the `/duplicate` quick action.
- **Directed `blocks` links are Premium+.** Free has only undirected `relates_to`.
- **Label deletion** removes the label from every issue and MR, open and closed. The
  glab documentation for `glab label delete` claims the opposite; the file follows the
  server's documentation. Labels can be archived natively from 18.11.

## The other half

`code-archaeology` is the excavation side: how someone later reconstructs what happened
and why. Its rules read backwards as a specification for this one — the motivating
problem, who reported it, the alternative rejected, and why something was removed are
exactly the things no diff can reconstruct, which is why they have to be written here.

## Tests

Each skill ships its pressure scenarios under `tests/`, with the baseline
behaviour they were written against. Run one against a fresh subagent, once
without the skill and once with it, and sandbox the agent — tell it `gh` is
unauthenticated and the deliverable is the commands it *would* run — so a test
can never mutate a real repository.

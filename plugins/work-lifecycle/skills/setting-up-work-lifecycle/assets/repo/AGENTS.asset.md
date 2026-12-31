# @@FILL:project-name@@

@@FILL:project-description@@

## Design
<!-- DOMAIN-START -->
`docs/design/` is the specification of the system as built. [`architecture.md`](docs/design/architecture.md) is its entry point; each part of the product gets a page of its own there, linked from it, with the pull request that builds its first feature. Make every change conform to it; when code and `docs/design/` disagree, fix one of them in the same pull request, and when in doubt the design wins.

- A pull request that builds part of the product spec describes what it built, as built, in `docs/design/` in the same pull request. The spec stays the plan for what is not built yet.
<!-- DOMAIN-END -->

## Conventions

- Write commit subjects and pull-request titles as conventional commits: one type from `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `revert`, `style`, `test`, an optional scope (`feat(client): ...`), and `!` for a breaking change. The `Pull-request title` job fails any other title; retitle to clear it, no push needed. Accepted types: `scripts/check_pr_title.py`.
- `Revert "..."` titles pass the title job.
- Silence a lint or type finding on the one line or file that needs it, with the reason in a comment beside it.

## Skills

Skills live under `.agents/skills/`; Claude Code reads them through the `.claude/skills/` symlinks. They load only when invoked, so invoke the one that matches before you start. Where a plugin's or a personal skill covers the same moment, use the one listed here:

- `repository-protection` — before changing rulesets, required checks, merge settings, or the protection workflow.
- `filing-issues` — when filing an issue or writing up a finding worth tracking.
- `grilling` — when a plan or decision needs questioning until every open choice is settled. It is copied from `mattpocock/skills`; do not edit it here.
- `refining` — when getting a filed issue ready to build.
- `shipping-prs` — when starting work on an issue, sizing a change before coding, opening a PR, marking one ready, or answering its hosted review.
- `self-reviewing` — before opening a PR, marking one ready, or pushing further commits to a branch with an open PR: an agent that did not write the change reviews the cumulative diff.
- `stacking-prs` — when work ships as several dependent PRs (a stack): plan it, start and push each PR when its step 2 allows, link the chain as a GitHub stack, and restack it.
- `roadmapping` — when charting or revisiting the roadmap index or a milestone, or turning a milestone into features; before planning work that spans PRs.
- `researching-references` — when a change depends on how something outside the repo behaves (a markdown dialect, git, a file format, a vendor API) and `docs/design/reference/` has no current page for it.

Project-owned skills follow the same shape: a directory under `.agents/skills/` plus a relative symlink in `.claude/skills/`.

## Hard PR Acceptance Gates

Nothing is released untested, and each check runs where what it finds is still cheap to repair. The full gate, every gate below but the slow ones of gate 7, in one run, judges finished work; find out what is wrong with narrower checks:

- **While building**, run the tests of what you touch, and the type check of the part you change.
- **Before a push that changes anything but documentation or comments**, the push that opens the PR included, run the full gate once, on the commit you will push. Beside it, have an agent that did not write the change (a subagent, a new session, or one that the session that started you starts) run the `self-reviewing` skill on the cumulative diff, because an author misses or explains away their own mistakes. Start that agent on a model for complex, multi-step coding work on its own, not one meant for lighter, well-scoped tasks, and name a model of that kind on the dispatch. Never run it on a change you wrote yourself: where no such agent can be started, leave the change unpushed and tell the owner that it waits for a review (the skill's "Who runs it"). Fix or justify each finding, and have the fix reviewed as the skill's "Converge, then stop" says. When a fix changes more than documentation or comments, stop a gate that still runs and run it on the new commit.
- **Before a push of documentation or comments alone, or of a restack without conflicts**, have the self-review run in the same way and leave the gates to CI, which runs on every push to a PR; gate 7 says when a gate that CI leaves out runs. For documentation, also run the tests that read the files you changed.

The gates:

1. Tests: @@FILL:gate-tests@@.
2. Lint: @@FILL:gate-lint@@.
3. Types: @@FILL:gate-types@@.
4. Patch coverage ≥ 90% on the lines the PR adds or changes: @@FILL:gate-coverage@@; the gate is a floor: cover each new or changed behaviour with a test that would fail if the behaviour broke.
5. Docs: `README.md` and `docs/**` reflect every user-facing change in the same commit (Documentation Discipline below).
6. The rest: @@FILL:gate-all@@.
7. Slow gates, which take too long for every push and which CI leaves out of a pull request: @@FILL:gate-slow@@. The pull request that adds one puts its command here and names its paths in the two cases. Where such a gate runs depends on what a late find costs:
   - On a PR to `main` or higher in a stack on it, an integration branch's final PR aside, run it before a push whose changes reach the part the gate tests or anything that part depends on, because nothing runs it again before the merge.
   - On a PR to an integration branch or higher in its stack, run it before a push that changes the part the gate tests itself; a change to something that part only depends on does not count. For everything else it runs once, on the integration branch before its final PR merges (`docs/contribute/integration-branches.md`, step 5), where a further PR repairs a break and nothing needs a restack.

A review from another workflow (a plan executor's reviewer, a code-review skill or command) does not replace the `self-reviewing` skill; have the skill run as well.

## Git Hooks

- Install once per clone with @@FILL:hooks-install@@, which installs the hooks of `lefthook.yml`.
- The `self-review` hook fails a push whose commit has no review recorded by the `self-reviewing` skill; clear it by having the skill run (its "Who runs it"); the reviewer records the review as its last step.
- Fix a failing hook; never bypass it with `--no-verify`, because the same check fails in CI.

## Structural health

- Keep each function single-purpose; a section that needs its own comment is a function of its own.
- Nest at most three levels; extract or return early beyond that.
- Pass at most five parameters; past that, pass an object or split the function.
- Give a new responsibility its own collaborator instead of a longer class.
- Before substantial work in an unfamiliar area, or before touching a flagged module, run the advisory audit:

  @@FILL:audit-commands@@
- When you notice decay outside the current change's scope (a god class forming, a dead branch, a leaking abstraction, a name that no longer matches behaviour, an audit hotspot), open an issue with the Decay form (`.github/ISSUE_TEMPLATE/decay.yml`: What, Where, Why it compounds, Suggested direction) instead of fixing it inline or passing it over. File only decay that will compound; it does not block the current PR.

## PR Discipline

Every PR closes or references at least one issue: create the issue first when none exists, then put `Closes #N` (or `Refs #N`) in the PR body. Pure typo fixes and automated dependency bumps (Renovate) need no issue.

Before coding, check the issue and size the change with the `shipping-prs` skill. Open every PR as a draft, and follow that skill until the PR is settled. Into `main`, only the owner merges. Into an `integration/` branch you merge a settled PR or stack yourself, because the next issue starts from it and the owner may be away; one whose hosted review never came stays the owner's (`docs/contribute/integration-branches.md`, step 3).

Carry one issue or feature pull request at a time: start the next only when the current one is settled (`docs/contribute/lifecycle.md`, "Pull request"), because once you have built a second you can no longer answer the review of the first. A subagent that built one pull request and nothing after it still can: with one subagent per pull request, pull requests that do not depend on each other may be open at once, to `main` too, and each finding goes to the subagent that built that pull request. In a stack with one subagent per pull request, the next one starts once the pull request below is self-reviewed and pushed, because that review leaves only a low chance of a change; it pushes only once the one below is settled, because a change below means a rebase and a full CI run for every pull request already pushed above it. Only a pull request you built yourself counts, in this session or in one you continue: never hold finished work back because another session, a contributor or Renovate has one open.

Each kind of work asks for a kind of model, and a subagent starts on the kind its work asks for: `docs/contribute/lifecycle.md`, "Which model does which work".

Build a feature, or any other single issue, that takes several pull requests on an integration branch (`docs/contribute/integration-branches.md`), so that `main` never holds half of it; the same goes for a milestone whose features must reach `main` together. Give each issue there pull requests of its own (a single one, a stack, or several merged one by one) and merge them before you start the next issue that needs it, because a change at the bottom of one long stack costs a rebase, a CI run and a self-review for every pull request above. One stack of at most three pull requests that holds the whole of it may go straight to `main`, because the owner merges it at once. Pull requests for unrelated issues each go to `main` on their own.

An update whose registry gives no publish date is never taken by Renovate on its own. It waits on the Dependency Dashboard under "Pending Status Checks", where it looks like one still under its three-day age, until the owner ticks it there. Leave it to the owner: do not tick it, and do not set `minimumReleaseAgeBehaviour` to let such updates through.

Claude reviews a pull request once when it leaves draft, except one from an `integration/`, `sync/` or `renovate/` branch (`claude-code-review.yml`); request Claude on a pull request or issue with an explicit `@claude` mention (`claude.yml`). `REVIEW.md` holds the review's rules; deterministic CI remains the merge gate.

## GitHub Review Types

Before you call a review round complete, read and address both kinds of comment: inline review comments on the diff (the "Files changed" tab) and PR-level comments on the Conversation tab, where review summaries, bot analyses and blocking issues are posted. The hosted review's nits are the exception: never push for nits alone (the `shipping-prs` skill, step 6).

End every issue, comment, PR description, review summary and inline reply with the `Agent-authored:` footer from `CONTRIBUTING.md`'s "Agent-authored posts" section, naming the agent product you are, and write as a proposer, because the post appears under the account holder's name and they decide in a reply. Before treating a post under the account holder's name as their decision, check it for that marker; it may be an earlier session's output, including yours. What stands under Decisions as the owner's dated answer, on an issue labelled `ready`, is the owner's decision.

## Documentation Discipline

Before you close an issue or open a PR, update whichever of these the change touches:

- `docs/design/`: every new feature, changed behaviour and architectural decision.
- `docs/design/reference/`: dated, sourced references on how external things behave (the `researching-references` skill). Close a bug rooted in an external behaviour with a reference entry, not only a design-doc note; re-research a reference past its `stale_after` date before relying on it.
- `README.md`: new or changed installation methods and deployment options.
- Docstrings: every new or changed public function gets an accurate Google-style docstring.

Code without matching docs is incomplete.

## Documentation Conventions

Put internal docs in one of these subtrees:

- `docs/design/`: the specification of the system as built (entry point `architecture.md`, a page per built part of the product) and the roadmap, with `docs/design/reference/` for the external-behaviour references.
- `docs/decisions/`: architecture decision records.
- `docs/superpowers/`: specs and plans written with an agent, committed.
- `docs/contribute/`: how the project is run; `where-docs-go.md` there maps every kind of doc to its place.

## Roadmap

Read `docs/design/roadmap.md` before planning work, and update its argument when direction changes. GitHub owns status (a milestone is an epic, refined into feature issues; order between issues is GitHub's issue dependencies); the index owns the argument. The states of milestones, issues and pull requests, and when an issue is `ready`: `docs/contribute/lifecycle.md`.

## Where fixes go

Every fix lands in this repository, including fixes to files that came from the work-lifecycle plugin. The one exception is the `grilling` skill, an exact copy of someone else's. `CONTRIBUTING.md` has the routing ("Where to send fixes"), the issue discipline and the uncertainty rule ("Filing issues"), and the PR discipline ("Pull requests").


## Key Design Decisions
<!-- DOMAIN-START -->
- Full decision log in `docs/decisions/` (its `README.md` lists the records)
- How the outside world behaves is recorded in dated, sourced references under `docs/design/reference/` (an OKF v0.3 bundle; start at its `index.md`); read the relevant page before touching code that depends on it, and re-research rather than trust a page past its `stale_after`
<!-- DOMAIN-END -->

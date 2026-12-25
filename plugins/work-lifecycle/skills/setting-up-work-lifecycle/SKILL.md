---
name: setting-up-work-lifecycle
description: >-
  Use when a new or young repository should get an agreed way of working for agents: asked to "set up the workflow", "set up issues, pull requests and reviews", "set up a roadmap", "bootstrap this repository" or "make agents work here the way we work elsewhere", or asked to install any of the skills roadmapping, refining, filing-issues, shipping-prs, stacking-prs, self-reviewing, researching-references or repository-protection into a repository.
---

# Setting up the work lifecycle

This installs nine skills into the repository, with the documents, issue
forms, scripts, hooks, workflows and rulesets they rely on. The files are
copied from `assets/repo/` beside this page and belong to the repository
afterwards. It installs all of it or nothing: the skills name each other and
`docs/contribute/lifecycle.md`, so a part of them points at what is missing.

**Asked for only a part** ("just the pull-request skills"): decline, give that
reason, offer the whole install, and end your turn there. Write nothing, not
even a branch or a trimmed copy, until the owner accepts the whole.

These hold in every step:

- Copy skill files; never write, summarise, shorten or reword their text, in
  the files or in the report. Two installs then have the same skills.
- Keep what a file of the owner's already holds, as the check at the end of
  section 3 tests it.
- Leave the project's choices to the project. Add no test framework, linter,
  type checker, CI job or dependency except those this page or
  [manifest.md](manifest.md) names.
- Stay with the install: do not review or change the project's own code,
  chart a roadmap, file an issue or open a pull request for its work.

## 1. Audit

Read only, and report what the repository has:

- language, toolchain and dependency manager; Python version pins; whether
  the owner has ruled out Python or `uv`;
- the commands for tests, lint, format, types and coverage that are configured
  now, and the result of the test, lint, format and type commands, each run
  once in a form that changes no file;
- `AGENTS.md`, `CLAUDE.md` and other agent instructions; `CONTRIBUTING.md`,
  `REVIEW.md`, issue forms, a pull-request template;
- CI workflows and their names; a hook runner, hooks in `.git/hooks/`,
  `git config core.hooksPath`; Renovate, at any path it reads, or another
  updater;
- the default branch. One that is not `main` is no conflict; it goes on the
  owner's list;
- the GitHub remote, its labels and milestones; whether `gh` works, and with
  what rights;
- whether the repository is private, where it has a remote on GitHub
  (`gh repo view --json isPrivate`).

## 2. Present before writing

Before the first file is written or branch is made, post a message with three
lists:

1. **Created**: the files of [manifest.md](manifest.md) that do not exist yet,
   the symlinks, and what the scripts will run on (`uv`, or a rebuild).
2. **Added to**: each existing file, and the sections or entries it gains,
   dependency and configuration files included.
3. **Conflicts**: ask the owner how to settle each.
   - an addition that would fail the check at the end of section 3;
   - a Python repository whose owner rules out `uv`: the kit's scripts,
     workflows and hook command run through it there. The owner accepts `uv`
     as a development tool or asks for the rebuild;
   - a CI workflow that is not named `CI`;
   - an active hook runner other than lefthook, or a git hook or
     `core.hooksPath` that `lefthook install` would displace or stop at;
   - an updater's configuration at another path than the kit's
     `renovate.json5`;
   - what [manifest.md](manifest.md) names as a conflict: a Python pin below
     3.14, a copied `.python-version` that the project's `requires-python`, CI
     or another tool does not allow, findings of the repository's own linter,
     formatter or type checker on the kit's files, a `CLAUDE.md` with other
     content;
   - a rule of the repository that cannot be followed together with the kit's.
     A rule on the same subject that can be followed as well is no conflict;
     both stay.

Ask the owner to confirm, and wait. When the owner cannot answer:

- with a conflict, stop: write no file, and report the conflict;
- without one, go ahead, and repeat the three lists at the top of the report.

## 3. Copy

Work on a branch, never on the default branch: `chore/work-lifecycle`, unless
the session was given one.

- Copy each file on the manifest's list with the command there. It leaves
  existing files alone and prints them.
- Create the `.claude/skills/` symlinks and `CLAUDE.md` as the manifest says.
- Where the owner has a file with the same role at another path, a workflow
  named `CI` or a Renovate configuration the owner keeps, add the kit's
  entries to that file and delete the kit's copy. Every installed place that
  names the kit's path then names the owner's.
- Add to each file the command printed, and to each owner's file of the same
  role:
  - Put the kit's sections after the owner's last line, in the kit's order and
    with the kit's wording. Leave out the kit's own title, and with it the
    title and description slots of `AGENTS.md`. In another file where text
    stands between the title and the kit's first heading, as in
    `CONTRIBUTING.md`, keep the title, as a heading at the level of the kit's
    sections, so that the text does not join the owner's last section.
  - Where the owner has a section with the same heading, put the kit's lines
    at the end of that section.
  - In YAML, TOML and JSON, put each entry under the existing key it belongs
    to, as the kit's hooks in an existing `lefthook.yml`.
  - Never retitle, reorder, merge or reformat what is there, and never put a
    kit command in place of the owner's.
- Check every file that existed, now and again after section 5, against the
  commit the branch started from, and restore what is missing:
  - Markdown and other plain text: `git diff --numstat <commit>` shows 0
    deleted lines.
  - YAML, TOML, JSON and lock files: every comment that was there is still
    there. In the parsed content, every key and value is still there with the
    same value, and lists only gain items. Add entries by editing the text in
    place or with the dependency manager's own command, never by loading the
    file and writing it back from a parser, which drops the comments.

## 4. Fill the fact slots

Each `@@FILL:<name>@@` is a fact about this repository.
[manifest.md](manifest.md), "Fact slots", says what goes in each.

- Fill it from the audit: the owner's test command goes in as the owner wrote
  it. Ask the owner for what the repository cannot answer.
- Write `none yet` for a gate whose tool the repository does not configure. It
  counts as filled; choosing the tool is the project's decision.

## 5. Wire the enforcement

- **Scripts.** With Python in the repository, or an owner who has accepted
  `uv`, keep them as copied and run them through `uv`. Without Python, when
  the owner has not accepted `uv` or cannot answer, rebuild each in the
  repository's toolchain by [other-toolchains.md](other-toolchains.md). A
  Python repository whose owner asked for the rebuild is treated as one
  without Python from here on. After a rebuild, every installed place that
  names a script names the rebuilt one, and the lines that show the form of a
  pin follow the rebuilt checker. Beyond these, and a path replaced in
  section 3, no line of a skill changes.
- **The kit's tests.** The manifest, "The scripts and their tests", says when
  they are installed and what pytest needs to run them.
- **Hooks.** The runner is lefthook, in every language. It must be findable
  when git runs the hook; a hook that cannot find it lets every push through.
  - In a Python project, add `lefthook` to the development dependencies,
    commit the lock file with it, and run the `hooks-install` command in the
    owner's clone.
  - Elsewhere, run that command in the owner's clone only when lefthook is
    already on the machine. Otherwise put lefthook in a scratch directory for
    the proofs, and leave the installation to the owner's list.
- **CI.** The kit's jobs run in a workflow named `CI`, and `CI Success` needs
  each of them. The project adds its own test and lint jobs later; add none.

Commit the install's files and nothing else that lies in the tree, such as
`__pycache__/`. Subjects are conventional commits and follow the repository's
own rules for messages.

## 6. Prove each guard

A guard you have not seen refuse something is not installed. Work in a
throwaway clone in a scratch directory, with its `origin` set to a new bare
repository there, so that nothing reaches GitHub or stays in the owner's tree.
Name the rebuilt command where a script was rebuilt. No proof uses
`--no-verify` or another way round a hook; the clone's test commits follow the
repository's rules like any other.

| Guard | Do | Must happen |
|---|---|---|
| Self-review hook | run the `hooks-install` command in the clone, then `git push origin HEAD` | refused with "no recorded self-review" |
| Pull-request title | `uv run python -m scripts.check_pr_title "Update things"` | exit 1 |
| Reference pages | add a page without frontmatter to `docs/design/reference/`, then `uv run scripts/check_references.py` | exit 1, with an error for that page only |
| Merge method | merge a branch `feat/x` with `git merge --no-ff`; put a stub `gh` first on `PATH` that prints `[{"head":{"ref":"feat/x","repo":{"full_name":"o/r"}}}]`; then `REPO=o/r uv run python -m scripts.check_merge_method <commit before the merge> HEAD` | exit 1, "merge commit from `feat/x`" |
| Left-out files | for each path under `scripts/` or `tests/` on the manifest's list that was left out or rebuilt elsewhere, and for each kit path whose copy section 3 deleted: `git grep -n -F '<path>'`; for a rebuilt script also `git grep -n -F 'scripts.<name>'` | no output; a hit that is the owner's own path is right; where there is no such path, say so |
| Fact slots | `git grep -n '@@FILL:'` | no output |

Start each script without real input, which shows that its command works:

| Command | Must happen |
|---|---|
| `uv run python -m scripts.check_self_review --help` | usage, exit 0 |
| `uv run scripts/check_references.py --help` | usage, exit 0 |
| `uv run python -m scripts.labels --help` | usage, exit 0 |
| `uv run python -m scripts.check_merge_method --help` | usage, exit 0 |
| `uv run python -m scripts.check_pr_title` | usage, exit 2 |
| `uv run python -m scripts.check_protection < /dev/null` | "the live state: not JSON", exit 2 |

Run the kit's tests in the clone too, with the manifest's command, copying
them there first where they were left out; for rebuilt scripts, run the
rebuilt suite. In the repository, run the owner's own test command again, and
each lint, format and type command the audit found, in the same form: every
result is the same as in the audit, apart from findings on the kit's files that
the owner accepted. Fix what fails, commit, and prove it again.

## 7. The owner's list

Only the owner can do these; put them in the report with the exact commands:

- create the labels: the commands `uv run python -m scripts.labels` prints,
  pasted in full;
- add the repository secret `RELEASE_TOKEN`, a repository admin's token, which
  `protection.yml` needs, and `CLAUDE_CODE_OAUTH_TOKEN`, which the hosted
  review needs;
- add the project's test job to `CI Success` before installing the Renovate
  app. `renovate.json5` lets minor, patch, digest and pin updates and the
  weekly lock file refresh merge themselves once `CI Success` passes, and in a
  fresh install that runs none of the project's tests;
- install the Claude GitHub App and the Renovate app;
- in a private repository: rulesets need a paid plan
  (`docs/contribute/repository-protection.md`, "Plan limits") and code scanning
  needs GitHub Code Security. Without the first, the apply job of
  `protection.yml` fails; without the second, the `CodeQL` workflow fails and
  the code scanning rule of `protect-main.json` holds every pull request. Make
  the repository public or get both before applying protection;
- apply protection the first time, with the `Repository protection` workflow.
  Add `RELEASE_TOKEN` before merging the install and that merge applies
  protection by itself; added later, the first run fails and the workflow is
  started by hand;
- make the hooks work in every clone: in a Python project, sync the
  development dependencies, then run the `hooks-install` command; elsewhere,
  install lefthook on the machine first, from the system's package or the
  repository's own toolchain, then run that command. Name
  `uv tool install lefthook` only to an owner who accepts `uv`;
- where the default branch is not `main`: rename it to `main`. The kit's
  workflows, skills and pages say `main` throughout, and the install does not
  reword them. Do this before the install is merged.

## 8. Hand over

The install ends as commits on its branch. This skill does not push or open a
pull request; the owner's or the session's instructions decide that. Say in
the report what comes next:

- Before its first push, the branch goes through the installed
  `self-reviewing` skill like any other, which records the review the pre-push
  hook asks for. Name no way to skip, exclude or bypass a hook, also not the
  one its message prints.
- The next step is charting the roadmap with the installed `roadmapping`
  skill.
- For tests, the `test-practice` plugin sets up what the project lacks.

End with a report that has these parts, in this order:

1. **Presented**: the three lists of section 2, and what was assumed for an
   owner who could not answer.
2. **Added to existing files**: per file, each section or entry it gained.
3. **Slots**: each slot and its value.
4. **Proofs**: one line for each of the six guards, with the command and what
   it gave; one line for the scripts' commands and one for the kit's tests;
   for a rebuild, one line per script with the cases proven out of those
   listed; what the repository's own linter says about the kit's scripts.
5. **Not done**: anything skipped or not proven, with the reason.
6. **The owner's list**.
7. **Next**.

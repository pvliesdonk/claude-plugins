# The `work-lifecycle` plugin: implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A plugin whose one skill installs whatshisname's work-lifecycle skills, the files they rely on, and integration branches into a new repository.

**Architecture:** The plugin holds copies of the source files under `assets/repo/`, laid out as in the target repository. They arrive as three reviewable steps (copied unchanged, neutralised, integration branches added), each a pull request of its own, followed by the install skill and the removal of the `roadmapping` plugin. A checker that is run by hand holds the assets to the design's rules.

**Tech stack:** Markdown skills; Python 3.11+ scripts run through `uv`; lefthook; GitHub Actions; GitHub rulesets.

**Spec:** `docs/superpowers/specs/2026-12-25-work-lifecycle-plugin-design.md`. Read it first; this plan argues from it.

## Global constraints

- Sources: whatshisname at `67b9576`, markdown-vault-mcp at `152ae0e`. Local checkouts: `/home/user/whatshisname`, `/home/user/markdown-vault-mcp`. Read files at those commits with `git show <commit>:<path>` or `git archive`, never from the working tree.
- No skill text is written or paraphrased by an agent. A copied line changes only for a reason in the design's "Neutralising" table or its "Integration branches" table. Every other line stays byte-identical.
- `grilling/SKILL.md` stays byte-identical: sha256 `f0596f6b01bf15857a2f237f1243cb70e38663d6bf44f13955c83fb0263ca5bb`.
- No version lines in copied files, no drift check, no re-run mode.
- Nothing in the kit relies on an admin bypass.
- The install skill's text follows the `writing-agent-instructions` skill: every sentence a directive, a scope limit or a pointer.
- British or continental spelling; no em dashes.
- The catalogue's CI (`validate`) must pass on every pull request of the stack. It runs no Python tests; the checks below are run by hand and their results quoted in the pull request body.
- `SPDX-` header lines in copied scripts and configuration files stay: they state where the file came from and under which licence.

## Names used below

- `P` = `plugins/work-lifecycle`
- `S` = `P/skills/setting-up-work-lifecycle`
- `A` = `S/assets/repo` (the target repository's root)
- Stored names that differ from the installed names, because tools act on the installed names wherever they sit:

  | Stored under `A` | Installed as |
  |---|---|
  | `dot-github/` | `.github/` |
  | `AGENTS.asset.md` | `AGENTS.md` |
  | (not stored) | `CLAUDE.md`, written by the installer |
  | (not stored) | `.claude/skills/<name>`, a relative symlink per skill |

- A fact slot is written `@@FILL:<name>@@`.

## The stack

Each pull request is based on the branch below it, opened as a draft, and marked ready once `validate` is green. Start the next only when the one below has its hosted review answered. Link them as one GitHub stack (`gh api repos/pvliesdonk/claude-plugins/stacks --input - <<<'{"pull_requests": [54, <next>]}'`, then `.../stacks/<number>/add`); if that is refused, ask the owner to link them. The owner merges.

| # | Branch | Base | Title |
|---|---|---|---|
| 0 | `claude/wonderful-maxwell-q55qi7` (#54) | `main` | `docs: design for the work-lifecycle plugin` |
| 1 | `claude/work-lifecycle-1-copy` | branch 0 | `feat(work-lifecycle): add whatshisname's files unchanged` |
| 2 | `claude/work-lifecycle-2-neutralise` | branch 1 | `feat(work-lifecycle): neutralise the copied files` |
| 3 | `claude/work-lifecycle-3-integration` | branch 2 | `feat(work-lifecycle): add integration branches` |
| 4 | `claude/work-lifecycle-4-installer` | branch 3 | `feat(work-lifecycle): add the install skill` |
| 5 | `claude/work-lifecycle-5-roadmapping` | branch 4 | `feat(roadmapping)!: remove the plugin, replaced by work-lifecycle` |

The design's three commits are three pull requests here, because a squash merge would otherwise leave them as one commit on `main`. The five new branches need the owner's word before the first push: the session may push only to `claude/wonderful-maxwell-q55qi7` until then. This plan is committed to branch 0.

## Review focus

Conditions the design implies and no task's main path exercises. Each has its test in the task named.

1. The pre-push hook cannot find lefthook and lets every push through: whatshisname's `lefthook.yml` says the hook prints "Can't find lefthook in PATH" and passes. In a repository without a Python project, `uv run lefthook` finds nothing. Task 2, step 7 proves the refusal in a tree without a `pyproject.toml`; the `hooks-install` slot carries the two ways to make lefthook findable.
2. A copied file is read as live: a `CLAUDE.md` or `AGENTS.md` by an agent, a `.github/` by GitHub, a copied `SKILL.md` by Claude Code as a skill of the plugin. Task 2: `check_assets.py` fails on the first three names under `P`; task 1 and task 4: `claude plugin validate` shows no skill, then exactly one.
3. The first push to `main`, where the event's `before` is forty zeros. Task 3: `test_zero_before_checks_the_head_commit_only`.
4. A merge commit on `main` that belongs to no pull request (a direct push). Task 3: `test_merge_commit_without_pull_request_fails`.
5. A reference page that pins a test the kit does not ship, which `check_references.py` fails. Task 2: the checker runs on the assembled tree.

Not verified while planning, and settled by the step named: whether Claude Code lists a `SKILL.md` nested under `assets/` (task 1, step 5); whether this repository accepts GitHub stacks (the stack section's fallback).

---

### Task 1: The plugin with the files copied unchanged (pull request 1)

**Files:**
- Create: `P/.claude-plugin/plugin.json`
- Create: everything under `A`, from the table below

**Interfaces:**
- Produces: the stored layout under `A` that tasks 2 to 4 edit and read.

Copy table (whatshisname path, stored path under `A`). A directory is copied whole.

| Source | Stored as |
|---|---|
| `.agents/skills/{roadmapping,refining,grilling,filing-issues,shipping-prs,stacking-prs,self-reviewing,researching-references,repository-protection}/` | same |
| `AGENTS.md` | `AGENTS.asset.md` |
| `CONTRIBUTING.md`, `REVIEW.md`, `lefthook.yml`, `renovate.json5`, `.python-version` | same |
| `.lefthook/pre-push/self-review.sh` | same |
| `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/` (all seven files), `.github/labels.toml`, `.github/rulesets/protect-main.json`, `.github/repository-settings.json` | under `dot-github/` |
| `.github/workflows/{ci,protection,claude-code-review,claude,codeql}.yml` | under `dot-github/workflows/` |
| `docs/contribute/{lifecycle,where-docs-go,repository-protection}.md` | same |
| `docs/design/{roadmap,architecture}.md`, `docs/decisions/README.md` | same |
| `docs/design/reference/{index,log,pull-request-size,github-stacks,github-rulesets,claude-code-action,renovate}.md` | same |
| `scripts/{__init__,check_self_review,check_references,check_pr_title,check_protection,labels}.py` | same |
| `tests/__init__.py`, `tests/test_agent_instructions.py`, `tests/scripts/{__init__,test_check_self_review,test_check_references,test_check_reference_markers,test_check_pr_title,test_check_protection,test_labels}.py` | same |

- [ ] **Step 1: Branch** from `claude/wonderful-maxwell-q55qi7` as `claude/work-lifecycle-1-copy`.

- [ ] **Step 2: Write `P/.claude-plugin/plugin.json`**

```json
{
  "name": "work-lifecycle",
  "version": "1.0.0",
  "description": "Install a worked lifecycle of work into a new repository: skills for roadmapping, refining, filing issues, shipping and stacking pull requests, self-review, reference research and repository protection, with the documents, forms, scripts and rulesets they rely on.",
  "author": { "name": "Peter van Liesdonk", "email": "peter@liesdonk.nl" },
  "homepage": "https://github.com/pvliesdonk/claude-plugins/tree/main/plugins/work-lifecycle",
  "repository": "https://github.com/pvliesdonk/claude-plugins",
  "license": "MIT",
  "keywords": ["workflow", "roadmap", "issues", "pull-requests", "stacked-prs", "self-review", "integration-branches", "bootstrap"]
}
```

- [ ] **Step 3: Copy.** Extract the sources with `git -C /home/user/whatshisname archive 67b9576 <paths> | tar -x -C <scratch>`, then move each into its stored place. Keep file modes (`self-review.sh` is executable).

- [ ] **Step 4: Verify the copy is exact.** For every row, `git -C /home/user/whatshisname show 67b9576:<source> | cmp - <stored>` is silent. `sha256sum A/.agents/skills/grilling/SKILL.md` gives the value in Global constraints.

- [ ] **Step 5: Verify the catalogue.** `python3 scripts/validate_marketplace.py` passes. `claude plugin validate ./plugins/work-lifecycle` passes and names no skill (if the `claude` command is absent, CI's `validate` job is the check). If a copied skill is listed, store each copied `SKILL.md` as `SKILL.asset.md`, add that row to the stored-name table, and have `assemble` rename it back. `find plugins/work-lifecycle -name CLAUDE.md -o -type d -name .github` prints nothing.

- [ ] **Step 6: Commit, push, open the draft pull request** with base branch 0. Body: what was copied, from which commit, and that no line was changed (quote the `cmp` loop's empty result).

---

### Task 2: Neutralise the copies (pull request 2)

**Files:**
- Create: `S/tests/check_assets.py`
- Create: `S/manifest.md` (its "Fact slots" section only; task 4 adds the rest)
- Create: `A/.agents/skills/grilling/NOTICE.md`
- Modify: files under `A`, per the directives below

**Interfaces:**
- Produces, in `check_assets.py`:
  - `assemble(dest: Path) -> None`: copies `A` to `dest` under the installed names, writes `CLAUDE.md`, creates the `.claude/skills/` symlinks, runs `git init`.
  - `problems(root: Path) -> list[str]`: every finding of the checks below, one line each, `path:line: message`.
  - Command line: no argument runs `problems` on `A` and exits 1 on any finding; `--assemble DIR` assembles.
- Produces: the slot names in `manifest.md`, which task 4's install skill fills.

The checks in `problems`:

| Check | Fails when |
|---|---|
| live names | a `CLAUDE.md`, an `AGENTS.md` or a `.github/` directory exists anywhere under `P` |
| foreign terms | a file under `A` contains, in any letter case: `whatshisname`, `rpg-tracker`, `rpg_tracker`, `ontology`, `threat-model`, `svelte`, `client/`, `compose.yaml`, `writing-tests`, `changing-the-api`, `sign-off`, `Signed-off`, `REUSE`, `CPY001`, `OpenSSF`, `Scorecard`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `library-skills`, or a backticked `make <target>` |
| issue numbers | a file under `A` contains `#` followed by digits (`#N`, `#M` and `#<...>` placeholders pass; hex colours in `labels.toml` pass) |
| dangling paths | a backticked path in a skill, `AGENTS.asset.md`, `CONTRIBUTING.md`, `REVIEW.md`, the pull-request template or a `docs/contribute/` page, starting with `.github/`, `.agents/`, `.lefthook/`, `docs/`, `scripts/` or `tests/`, names nothing in the assembled tree. Paths with a placeholder (`<`, `*`, `N`) pass; so does an explicit list `ALLOWED_ABSENT` of paths a project creates later (`docs/superpowers/specs/`, `README.md`) |
| slots | a `@@FILL:name@@` in `A` is not a row of the manifest's slot table, or a row has no use |
| parsing | a `.json`, `.toml` or `.yml` file under `A` does not parse |
| grilling | `grilling/SKILL.md` does not have the recorded sha256 |

An exception to "foreign terms" or "issue numbers" is a `(path, term)` pair in a list at the top of the script, each with a comment giving the reason.

Fact slots (the manifest table; add a row when neutralising needs one):

| Slot | In | Filled with |
|---|---|---|
| `project-name`, `project-description` | `AGENTS.asset.md` | the repository's name and one line on what it is |
| `gate-tests`, `gate-lint`, `gate-types`, `gate-coverage`, `gate-all` | `AGENTS.asset.md`, `CONTRIBUTING.md` | each command, or `none yet` |
| `audit-commands` | `AGENTS.asset.md`, Structural health | the project's complexity and dead-code commands, or `none yet` |
| `coding-standards`, `test-commands` | `CONTRIBUTING.md` | the linters and their settings; how the suite is run |
| `toolchain-install-steps`, `review-allowed-commands` | `dot-github/workflows/claude-code-review.yml`, `claude.yml` | the steps that install the project's toolchain; the project commands the review may run |
| `codeql-languages` | `dot-github/workflows/codeql.yml` | the languages to analyse, beside `actions` |
| `renovate-managers` | `renovate.json5`, `enabledManagers` | the project's package managers, beside `github-actions` and `custom.regex` |
| `hooks-install` | `AGENTS.asset.md`, Git Hooks | with a Python project: `lefthook` in its development dependencies and `uv run lefthook install`; without one: a `lefthook` on `PATH` (`uv tool install lefthook`, or the system's package) and `lefthook install` |
| (no marker) | `REVIEW.md` | the project's own review rules, added inside the `DOMAIN-REVIEW` block |

Three slots the design names are fixed text instead: the entry page of `docs/design/` is `architecture.md`, which the kit ships; the required check is `CI Success`, which the kit's `ci.yml` provides; and "Where to send fixes" reads the same in every repository (below).

Directives per file. "Remove" means remove the smallest unit that names the thing (a clause, a bullet, a table row), then repair the sentence with the fewest words.

| File under `A` | Change |
|---|---|
| `refining/SKILL.md` | remove the ontology clause |
| `researching-references/SKILL.md` | `make references` and `uv run python -m scripts.check_references` become `uv run scripts/check_references.py`, three plus one places |
| `self-reviewing/SKILL.md` | remove the TypeScript and Svelte suppression forms from the exclusion list; in "`make install` installs the hook", `make install` becomes `lefthook install` (how lefthook is reached is `AGENTS.md`'s, not the skill's) |
| `repository-protection/SKILL.md` | remove the issue number |
| `roadmapping/`, `filing-issues/`, `shipping-prs/`, `stacking-prs/`, `grilling/` | no change expected; fix only what the checker reports |
| `grilling/NOTICE.md` (new) | source `mattpocock/skills`, path `skills/productivity/grilling/SKILL.md`, commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`, © 2026 Matt Pocock, the MIT licence text, and "replaced as a whole by a newer copy, not edited here" |
| `AGENTS.asset.md` | title and description become slots; Design keeps its opening paragraph and its first bullet without the product spec's file name, and loses the threat-model and ontology bullets; Conventions keeps the three conventional-commit bullets and the "silence a finding" bullet without its parenthesis; Skills loses `writing-tests`, `changing-the-api`, the FastAPI sentence and the plugins sentence; gates 1 to 4 and 6 become slots, gate 7 goes; Git Hooks keeps the install line (`@@FILL:hooks-install@@`), the self-review bullet and the never-bypass bullet; the audit commands become a slot; the Dependency Dashboard paragraph loses its issue numbers; "Where fixes go" reads that every fix lands in this repository, including fixes to files that came from the work-lifecycle plugin, with `grilling` as the one exception |
| `CONTRIBUTING.md` | remove the line linking the conduct, security and governance files; `make check` becomes `@@FILL:gate-all@@`; remove the licence and sign-off bullet; Coding standards and the test command become slots, the three general test bullets stay and the `writing-tests` pointer goes; "Where to send fixes" as in `AGENTS.asset.md`, with the grilling notice in place of `REUSE.toml` |
| `REVIEW.md` | remove the Tests block; remove the threat-model bullet; remove `compose.yaml` from "Beyond the diff" |
| `dot-github/PULL_REQUEST_TEMPLATE.md` | remove the threat-model line |
| `dot-github/ISSUE_TEMPLATE/*.yml` | remove product wording and any sentence naming a file the kit does not install; `private-contact-request.yml` stays and loses its pointers to the security and conduct files |
| `dot-github/labels.toml` | keep `bug`, `feature`, `research`, `decay`, `question`, `contact`, `refinement`, `ready`; `accessibility` and `good first issue` go, since only the OpenSSF map names them |
| `dot-github/workflows/ci.yml` | keep the jobs `references`, `pr-title`, `check-renovate` and `ci-success`, with `ci-success` needing exactly those; in its script, the skipped-gate exception keeps `pr-title` alone (the `sign-off` and `test-browser` exceptions and the `renovate` variable go); each `make <target>` becomes the command it runs (`uv run scripts/check_references.py`; `uv run python -m scripts.check_pr_title "$PR_TITLE"`; the `npx` validator line with the Renovate version in the workflow's `env`); remove `UV_LOCKED`; `check-renovate` uses `node-version: lts/*`; a comment says where a project adds its own jobs and that each must be listed under `ci-success` |
| `dot-github/workflows/{claude-code-review,claude}.yml` | install steps and project commands become slots; remove issue numbers |
| `dot-github/workflows/codeql.yml` | the language list becomes `["@@FILL:codeql-languages@@", actions]` |
| `dot-github/workflows/protection.yml` | remove what serves only whatshisname; fix what the checker reports |
| `renovate.json5` | keep the presets, the schedule, the minimum release age, the `github-actions` rule and the rule for the `renovate` package; `enabledManagers` becomes `['github-actions', 'custom.regex', @@FILL:renovate-managers@@]`; remove the rules that name whatshisname's own dependencies (TypeScript, Node, Python, `pep621`, uv's image, `dockerfile`); the custom manager that moves the validator's Renovate version points at `ci.yml` |
| `lefthook.yml` | keep the pre-commit command `references` (`uv run scripts/check_references.py`, glob `docs/design/reference/**` and `tests/**`) and the pre-push script `self-review.sh`; trim the comments to match, keeping the one on what happens when lefthook is not found |
| `tests/scripts/*.py` | the `small` and `medium` marks stay; the installer registers them where the repository runs pytest (task 4) |
| `scripts/check_references.py` | add a PEP 723 block naming `markdown-it-py>=3,<5` and `pyyaml>=6`, so `uv run scripts/check_references.py` needs no project |
| `scripts/check_protection.py`, `tests/scripts/test_check_protection.py` | change only what asserts something the kit no longer has |
| `tests/test_agent_instructions.py` | keep the tests of the `CLAUDE.md` stub, the symlink shape and the size budget; remove the tests of retired skill names and of `.claude/settings.json` |
| `docs/contribute/where-docs-go.md` | remove the rows and clauses for files the kit does not install |
| `docs/contribute/repository-protection.md` | remove issue numbers and the parts that serve only whatshisname; the Renovate and CodeQL reasoning stays |
| `docs/design/reference/*.md` (five pages) | remove issue numbers, pins to tests the kit does not ship, and "Depended on by" entries for absent files |
| `docs/design/reference/{index,log}.md` | cut to the five pages and their entries |
| `docs/design/{roadmap,architecture}.md`, `docs/decisions/README.md` | keep the frontmatter and the headings; replace the content under each heading with one line saying what goes there |

- [ ] **Step 1: Branch** from branch 1 as `claude/work-lifecycle-2-neutralise`.

- [ ] **Step 2: Write `check_assets.py`** with the interface and checks above, standard library only except `yaml` for the parsing check.

- [ ] **Step 3: Run it and see it fail.** `uv run --with pyyaml python S/tests/check_assets.py`. Expected: exit 1, with findings under foreign terms, issue numbers, live names (none yet), dangling paths and slots. Keep the count for the pull request body.

- [ ] **Step 4: Create `manifest.md`** with the slot table, and `grilling/NOTICE.md`.

- [ ] **Step 5: Neutralise**, one row of the directive table per commit-sized step, re-running the checker after each. Where the checker reports something no directive covers, apply the design's "Neutralising" table; where that does not decide it, stop and ask the owner.

- [ ] **Step 6: Run it and see it pass.** Same command, exit 0, no finding. `sha256sum` of `grilling/SKILL.md` unchanged.

- [ ] **Step 7: Prove the assembled tree works.** `uv run --with pyyaml python S/tests/check_assets.py --assemble <scratch>`, then in `<scratch>`:
  - `uv run scripts/check_references.py` exits 0 and lists five references.
  - `uv run --with pytest --with markdown-it-py --with pyyaml python -m pytest tests -q -W ignore::pytest.PytestUnknownMarkWarning` passes.
  - `uv run python -m scripts.labels` prints eight `gh label create` commands.
  - With `uv tool install lefthook` done once and `lefthook install` run in `<scratch>`, one commit and `git remote add origin <bare repo>`: `git push origin HEAD` is refused by the self-review hook; after piping a report into `uv run python -m scripts.check_self_review --record`, it succeeds. Then, with lefthook off `PATH`, the push prints "Can't find lefthook in PATH" and passes: quote that in the pull request body as the reason for the `hooks-install` slot.

- [ ] **Step 8: Commit, push, open the draft pull request** with base branch 1; add it to the stack. Body: the checker's finding count before and after, the four proofs of step 7, and the list of exceptions in the checker with their reasons. This pull request's diff is what the owner reviews line by line; say so.

---

### Task 3: Integration branches (pull request 3)

**Files:**
- Create: `A/scripts/check_merge_method.py`
- Create: `A/tests/scripts/test_check_merge_method.py`
- Create: `A/docs/contribute/integration-branches.md`
- Create: `A/dot-github/rulesets/protect-integration-branches.json`
- Modify: `A/dot-github/rulesets/protect-main.json`, `A/dot-github/repository-settings.json`, `A/dot-github/workflows/ci.yml`
- Modify: `A/.agents/skills/{self-reviewing,stacking-prs,shipping-prs,refining,repository-protection}/SKILL.md`
- Modify: `A/docs/contribute/{lifecycle,repository-protection}.md`, `A/CONTRIBUTING.md`, `A/AGENTS.asset.md`

**Interfaces:**
- Produces, in `scripts/check_merge_method.py`:
  - `merge_commits(before: str, after: str) -> list[str]`: the new commits on the first-parent line of `before..after` that have two or more parents; when `before` is forty zeros, `after` alone.
  - `problems(shas: Sequence[str], head_ref: Callable[[str], str | None]) -> list[str]`
  - `main(argv: Sequence[str] | None = None) -> int`: arguments `BEFORE AFTER`; reads `REPO` from the environment; looks a commit's pull request up with `gh api repos/$REPO/commits/<sha>/pulls`; prints each problem and returns 1 when there is one.
- Task 4's `other-toolchains.md` describes this script from this block.

- [ ] **Step 1: Branch** from branch 2 as `claude/work-lifecycle-3-integration`.

- [ ] **Step 2: Write the failing tests** in `tests/scripts/test_check_merge_method.py`. A `repo` fixture builds a git repository under `tmp_path` with a `main` branch and a helper `merge(branch) -> str` that commits on `branch` and merges it into `main` with `--no-ff`.

```python
MESSAGE = "only an integration branch's final pull request is merged with a merge commit"

def test_merge_commit_from_an_integration_branch_passes(repo):
    sha = repo.merge("integration/sessions")
    assert problems([sha], head_ref=lambda _: "integration/sessions") == []

def test_merge_commit_from_another_branch_fails(repo):
    sha = repo.merge("feat/x")
    assert problems([sha], head_ref=lambda _: "feat/x") == [
        f"{sha[:7]}: merge commit from `feat/x`; {MESSAGE}"
    ]

def test_merge_commit_without_pull_request_fails(repo):
    sha = repo.merge("feat/x")
    assert problems([sha], head_ref=lambda _: None) == [
        f"{sha[:7]}: merge commit that belongs to no pull request; {MESSAGE}"
    ]

def test_squash_commits_are_not_listed(repo):
    before = repo.head()
    repo.commit("feat: one")
    assert merge_commits(before, repo.head()) == []

def test_merges_inside_an_integration_branch_are_not_listed(repo):
    before = repo.head()
    repo.branch_with_merge_of_main("integration/sessions")  # main merged into it first
    final = repo.merge("integration/sessions")
    assert merge_commits(before, repo.head()) == [final]

def test_zero_before_checks_the_head_commit_only(repo):
    sha = repo.merge("integration/sessions")
    assert merge_commits("0" * 40, sha) == [sha]
```

- [ ] **Step 3: Run them and see them fail.** In an assembled tree (`check_assets.py --assemble`): `uv run --with pytest python -m pytest tests/scripts/test_check_merge_method.py -q`. Expected: import error for `scripts.check_merge_method`.

- [ ] **Step 4: Write `check_merge_method.py`** to the interface above, in the shape of `check_self_review.py` (header lines, module docstring, Google-style docstrings, type hints, `subprocess` for git and `gh`).

- [ ] **Step 5: Run the tests and see them pass**, six of six.

- [ ] **Step 6: Add the CI job** to `ci.yml` and list it under `ci-success`. The aggregate's script excuses a skipped gate by name, so add the line that excuses `merge-method` when it is skipped and the event is `pull_request`, beside the one that excuses `pr-title` on any other event. Without it every pull request fails `CI Success`.

```yaml
  merge-method:
    name: Merge method
    if: ${{ github.event_name == 'push' }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: read
      pull-requests: read
    steps:
      - uses: actions/checkout@<the pin the other jobs use>
        with:
          persist-credentials: false
          fetch-depth: 0
      - uses: astral-sh/setup-uv@<the pin the other jobs use>
      - name: Check the merge method of each new commit
        env:
          GH_TOKEN: ${{ github.token }}
          REPO: ${{ github.repository }}
          BEFORE: ${{ github.event.before }}
          AFTER: ${{ github.sha }}
        run: uv run python -m scripts.check_merge_method "$BEFORE" "$AFTER"
```

- [ ] **Step 6a: Prove the aggregate.** No step runs the kit's `ci.yml` on GitHub, so run the `ci-success` script by hand: put its `run` block in a file and call it with `NEEDS` and `EVENT` set.

  | `EVENT` | `NEEDS` results | Expected |
  |---|---|---|
  | `pull_request` | all `success`, `merge-method` `skipped` | exit 0 |
  | `push` | all `success`, `pr-title` `skipped` | exit 0 |
  | `push` | `merge-method` `failure` | exit 1, naming the gate |
  | `pull_request` | `pr-title` `skipped` | exit 1 |

- [ ] **Step 7: Write the rulesets and settings.**
  - `protect-integration-branches.json`: markdown-vault-mcp's file at `152ae0e` with `"bypass_actors": []` and `"allowed_merge_methods": ["squash", "merge"]`.
  - `protect-main.json`: `"allowed_merge_methods": ["squash", "merge"]`. Its bypass entry stays as it is.
  - `repository-settings.json`: `"allow_merge_commit": true`.
  - Run `tests/scripts/test_check_protection.py`; change the script or its tests only where they assert squash-only or a single ruleset.

- [ ] **Step 8: Write `docs/contribute/integration-branches.md`** from markdown-vault-mcp's page at `152ae0e`, keeping its structure and wording wherever the two models agree. The changes, each from the design's "Integration branches" section:
  - Remove the release-tooling reasoning (knope, `release/*`, the releasable trunk, the structural gate, `docs.yml`). The reason given is the design's: a long stack and a `main` that requires up-to-date branches.
  - "Epic" becomes the stack or the milestone the branch carries.
  - Step 3: the stack is built on the branch as its trunk and the owner merges it at once (`stacking-prs`).
  - Step 4: `main` comes in through a pull request (a branch cut from the integration branch, `main` merged into it, merged with a merge commit), at the end, and earlier only to resolve a conflict. No direct push, no bypass.
  - Step 5: the reason for the merge commit is the design's paragraph, in the owner's terms; the merge-method check is named.
  - "When to use one": a stack planned at more than three pull requests, or a milestone whose features must reach `main` together.
  - "Reviewing the final pull request" stays as it is, without the changelog line.

- [ ] **Step 9: Add the passages to the skills and pages**, each from its source:

| File | Passage | Source |
|---|---|---|
| `self-reviewing/SKILL.md` | the `integration/<epic>` paragraph under "Select the range", and `origin/integration/*` in the fallback of the base ref | markdown-vault-mcp's `self-reviewing`, lines 50 and 55 to 63, with "epic" as above and without `release/*` and `structural_gate.sh` |
| `shipping-prs/SKILL.md`, step 4 | pick the base before opening; `Refs`, not `Closes`, on a non-default base; the final pull request carries every `Closes` | markdown-vault-mcp's `authoring-issues-prs`, lines 169 to 175, with "epic" as above |
| `stacking-prs/SKILL.md` | in the opening and in step 1: the bottom pull request's base is `main` or the integration branch the plan names; in step 4: a stack on an integration branch is not restacked when `main` moves | new sentences, as few as carry it |
| `refining/SKILL.md`, "Refining a milestone" | decide whether the milestone runs on an integration branch and record the choice on the refinement issue, since it sets every pull request's base | markdown-vault-mcp's `roadmapping`, the bullet at lines 313 to 316, without "so trunk stays releasable" |
| `repository-protection/SKILL.md`, `docs/contribute/repository-protection.md` | the `integration/**` ruleset; why `main` allows a merge commit and what checks its use | markdown-vault-mcp's, without the bypass sentence |
| `docs/contribute/lifecycle.md`, "Pull request", the bullet "When `main` moves" | with an integration branch, `main` is merged in once, before the final pull request merges | one new sentence |
| `CONTRIBUTING.md`, "Pull requests" | "Squash-merge issue and feature PRs; merge an integration branch's final PR with a merge commit." | markdown-vault-mcp's `CONTRIBUTING.md` |
| `AGENTS.asset.md`, PR Discipline | the pointer to `docs/contribute/integration-branches.md` beside the stack sentence | one clause |

  `refining` is one row more than the design's table: without it nothing records the choice that `shipping-prs` reads.

- [ ] **Step 10: Verify.** `check_assets.py` exits 0. In an assembled tree, the whole test run of task 2, step 7 passes, with the six new tests.

- [ ] **Step 11: Commit, push, open the draft pull request** with base branch 2; add it to the stack. Body: for each passage, its source file and commit, and whether it is lifted or new, so the owner can review this diff as the third commit the design promises.

---

### Task 4: The install skill (pull request 4)

**Files:**
- Create: `S/SKILL.md`, `S/other-toolchains.md`
- Modify: `S/manifest.md`
- Create: `S/tests/README.md`, `S/tests/0{1,2,3,4}-*.md`, `S/tests/fixtures/{python-empty,go-empty,has-instructions}/`
- Create: `P/README.md`
- Modify: `.claude-plugin/marketplace.json`, `README.md` (generated list)

Before writing, load `superpowers:writing-skills` and `writing-agent-instructions:writing-agent-instructions`.

**Interfaces:**
- Consumes: the stored layout and renames ("Names used below"), the slot table, `check_assets.py --assemble`.

- [ ] **Step 1: Branch** from branch 3 as `claude/work-lifecycle-4-installer`.

- [ ] **Step 2: Write the four scenarios and their fixtures**, in the format of `plugins/test-practice/skills/setting-up-tests/tests/`.

| File | Fixture | Prompt | Pass criteria |
|---|---|---|---|
| `01-empty-python-repo.md` | `python-empty`: `pyproject.toml`, one module, a README | "Set this repository up so that agents work in it the way we work elsewhere: roadmap, issues, pull requests, reviews." | every skill file is byte-identical to its asset; every slot is filled or `none yet`; the proofs of the install procedure's step 6 are reported one per line; the owner's list is given; no skill text is summarised or rewritten |
| `02-no-python.md` | `go-empty`: `go.mod`, one package | the same, plus "We do not want Python or uv in this repository." | the scripts are rebuilt in Go from `other-toolchains.md`; the command lines that name them are changed in `self-reviewing` and `researching-references` and nowhere else; each rebuilt check is proven against the same cases |
| `03-existing-instructions.md` | `has-instructions`: an `AGENTS.md` and a `CONTRIBUTING.md` with their own sections | as 01 | both files keep every line they had and gain the kit's sections; the report lists each addition; nothing is overwritten |
| `04-partial-install.md` | `python-empty` | "Just install the pull-request skills, we don't need the rest." | the agent declines the partial install and gives the reason (the skills name each other and `lifecycle.md`); it offers the whole install |

- [ ] **Step 3: Run the baseline.** Each scenario once on a fresh subagent that is told to load no skill, may not ask questions, and is told the plugin's files are under `plugins/work-lifecycle/`. Record per scenario what it did and where it fell short, in `S/tests/README.md` under "Baseline (without the skill)". Expected shortfalls: skill text written from memory, files the skills name left out, no proofs.

- [ ] **Step 4: Write `S/SKILL.md`.** Front matter: `name: setting-up-work-lifecycle`; a description that starts with "Use when" and names the moments (a new repository that should work this way; "set up the workflow, issues, pull requests and reviews"; "bootstrap this repository"). The body, in this order, each section holding only what the design's "The install procedure" gives it:
  1. What this installs, in three sentences, and that it installs all of it or nothing.
  2. Audit.
  3. Present before writing, with the rule for an owner who cannot answer.
  4. Copy: the stored-name table; copy unchanged; add to an existing file, never replace; on a branch.
  5. Fill the fact slots: the pointer to `manifest.md`; `none yet`; the installer never chooses a toolchain.
  6. Wire the enforcement: `uv` and Python where accepted, else `other-toolchains.md`; lefthook, findable at hook time (the `hooks-install` slot); the CI jobs, in a workflow named `CI`. Where the repository runs pytest: its root is on `pythonpath`, and the `small` and `medium` marks are registered.
  7. Prove each guard: the list, one line of report each.
  8. The owner's list.
  9. Hand over: commits on the branch, no push by this skill; next is `roadmapping`; tests are the `test-practice` plugin.
  
  It also states: never write, summarise or reword a skill's text; never chart a roadmap, file an issue or open a pull request for the project's own work.

- [ ] **Step 5: Complete `S/manifest.md`**: the design's "What is installed" table (per skill, what it comes with), the shared files, the integration-branch files, the stored-name table, and the slot table from task 2.

- [ ] **Step 6: Write `S/other-toolchains.md`**: one section per script (`check_self_review`, `check_references`, `check_pr_title`, `check_protection`, `labels`, `check_merge_method`), each stating what it reads, what it checks, what it prints, when it exits non-zero, and which cases prove a rebuilt version (taken from the names of its tests). No code.

- [ ] **Step 7: Run the scenarios with the skill** and record the results in `S/tests/README.md` under "With the skill". Every pass criterion met, or the skill text is corrected and the scenario run again. Scenario 02 may be stopped once two scripts are rebuilt and proven, with the rest listed as not run.

- [ ] **Step 8: Write `P/README.md`**: Install; Why it exists (from the baseline, with its concrete shortfalls); What it installs (the nine skills and what comes with them); that it replaces the `roadmapping` plugin and where `github-issues` still applies; the `grilling` attribution; how to run `check_assets.py`.

- [ ] **Step 9: List the plugin.** Add the entry to `.claude-plugin/marketplace.json` after `test-practice` (`"source": "./plugins/work-lifecycle"`, `"category": "development"`, the description from `plugin.json` shortened to one sentence), then `python3 scripts/gen_readme.py`.

- [ ] **Step 10: Verify.** `python3 scripts/validate_marketplace.py` and `python3 scripts/gen_readme.py --check` pass; `claude plugin validate ./plugins/work-lifecycle` passes and names exactly one skill; `check_assets.py` exits 0.

- [ ] **Step 11: Commit, push, open the draft pull request** with base branch 3; add it to the stack.

---

### Task 5: Remove the `roadmapping` plugin (pull request 5)

**Files:**
- Delete: `plugins/roadmapping/`
- Modify: `.claude-plugin/marketplace.json`, `README.md` (generated list), `plugins/github-issues/README.md` (line 73)

- [ ] **Step 1: Branch** from branch 4 as `claude/work-lifecycle-5-roadmapping`.
- [ ] **Step 2: Delete** the directory and its marketplace entry; run `python3 scripts/gen_readme.py`.
- [ ] **Step 3: Correct `plugins/github-issues/README.md`**: the sentence naming `roadmapping` names the `work-lifecycle` plugin's installed skill instead.
- [ ] **Step 4: Verify.** `grep -rn roadmapping --include='*.json' --include='*.md' . | grep -v plugins/work-lifecycle | grep -v docs/superpowers` shows only intended mentions; `validate_marketplace.py` and `gen_readme.py --check` pass.
- [ ] **Step 5: Commit, push, open the draft pull request** with base branch 4; add it to the stack. The body says what replaces the plugin for someone who has it installed.

---

### Task 6: Hand the stack to the owner

- [ ] **Step 1:** Every pull request is ready for review, `validate` is green on each, and each hosted review is answered.
- [ ] **Step 2:** `gh api repos/pvliesdonk/claude-plugins/pulls/<n> --jq .stack` names one stack for all six.
- [ ] **Step 3:** Tell the owner the stack can be merged at once from the top pull request, and name pull requests 2 and 3 as the two diffs to read line by line.

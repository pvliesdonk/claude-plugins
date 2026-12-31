# work-lifecycle

Install a worked lifecycle of work into a new repository: nine skills that
carry work from an idea to a merged pull request, with the documents, issue
forms, scripts, hooks, workflows and rulesets they rely on.

## Install

```
/plugin marketplace add pvliesdonk/claude-plugins
/plugin install work-lifecycle
```

Then, in the repository to set up, ask for it: "set up the workflow, issues,
pull requests and reviews". The plugin's one skill,
`setting-up-work-lifecycle`, copies everything into the repository on a
branch. From then on the repository owns its copies: nothing runs from the
plugin, and nothing keeps the copies in step with it.

## Why it exists

The skills work as one system, together with files that lie outside them, so
a repository needs all of it or none. Fresh sessions without the install skill
were given the files and a list of where each goes, and asked to set a
repository up. The copy itself went right wherever that list said what to
copy: in the two Python repositories every skill file came out identical. The
procedure around it went wrong:

- One session committed straight to `main`. Two of the three asked for the
  whole setup presented nothing before writing; the third neither stopped nor
  said beforehand that it would change existing lines.
- In a repository with its own `AGENTS.md` and `CONTRIBUTING.md`, a session
  dropped 11 of the owner's lines, and replaced the owner's test command with
  one for a framework it had chosen itself.
- One session proved one guard of six, and told the owner to bypass the
  self-review hook for the first push.
- In a repository without Python, a session rebuilt the scripts but condensed
  their tests, so nothing showed that they did the same, and it reworded
  skill lines that had nothing to do with the scripts.
- Asked to "just install the pull-request skills", a session did so, and
  edited 143 lines of the three skills to cut what the user did not want. No
  hook or script came along to enforce what the skills say.

So the skill holds the procedure: audit, present before writing, copy
unchanged, add to the owner's files without losing anything in them, prove
each guard by seeing it refuse, and decline a partial install with the reason.
The scenarios and their recorded runs are in
`skills/setting-up-work-lifecycle/tests/`.

## What it installs

| Skill | Comes with |
|---|---|
| `roadmapping` | an empty roadmap index |
| `refining` | the page on the lifecycle of work, a place for decision records |
| `grilling` | its copyright and licence notice |
| `filing-issues` | `CONTRIBUTING.md`, six issue forms, the labels and the script that prints the commands to create them |
| `shipping-prs` | the pull-request template, the title check, the reference page on pull-request size |
| `stacking-prs` | integration branches: their page, their ruleset, the merge-method check and their reference page; the reference page on GitHub stacks |
| `self-reviewing` | `REVIEW.md`, and a pre-push hook that refuses a push without a recorded review |
| `researching-references` | the bundle of dated reference pages, its page template and its checker |
| `repository-protection` | the ruleset for `main`, the merge settings, the workflow that applies and checks them, CodeQL and Renovate |

Beside these: the `AGENTS.md` sections that make agents load the skills, a
`ci.yml` with the kit's own checks, the hosted review workflows, and the
scripts' tests. The full list is in
`skills/setting-up-work-lifecycle/manifest.md`. The scripts are Python and run
through `uv`; where a repository does not want either, the skill rebuilds them
in its toolchain.

It leaves the choice of test framework, linter and type checker to the
project. For tests, use the `test-practice` plugin.

## Other plugins in this catalogue

This plugin replaces the stand-alone `roadmapping` plugin, which the catalogue
no longer carries: the `roadmapping` skill installed here works with the
milestones, issues and pull requests of the other eight.

- **`github-issues`**: still the one to use in a repository without this kit,
  for writing and triaging issues. In a repository with it, the installed
  `AGENTS.md` tells agents to use `filing-issues`.

## Credits

`grilling` is an exact copy from
[mattpocock/skills](https://github.com/mattpocock/skills), © 2026 Matt Pocock,
MIT. Its source commit and licence are in the `NOTICE.md` that is installed
beside it.

## Checking the assets

The catalogue's CI does not check the files under `assets/`. Run this from the
catalogue's root after changing one:

```bash
uv run --with pyyaml python plugins/work-lifecycle/skills/setting-up-work-lifecycle/tests/check_assets.py
```

It reports what must not be in them: a name or issue number of the repository
they came from, a path that names nothing after an install, a fact slot the
manifest does not list, a file that does not parse, the name of a Claude, GPT
or Gemini model. It also reports an asset that lacks its description of a
kind of model. With `--assemble DIR` it builds the installed tree in `DIR`,
where the scripts' own tests can run.

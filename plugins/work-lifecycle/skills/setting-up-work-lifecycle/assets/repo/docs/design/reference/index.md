---
okf_version: "0.3"
---

# External behaviour references

Each page here records how something outside this repository behaves, with
its sources and the date it is due for review. `uv run scripts/check_references.py` checks the
frontmatter of every page and of this bundle.

- [claude-code-action's subprocess isolation, its commits, and Claude Code's sandbox](claude-code-action.md):
  when the action installs bubblewrap and socat, what the env scrub does,
  and how a command fails when the sandbox cannot start. The workflows use
  neither; read it before bringing either back. Also
  which author and trailers Claude's commits carry: a `Co-authored-by`
  line.
- [Pull request size and review effectiveness](pull-request-size.md): what
  review studies, practice guides and coding-agent benchmarks say about
  the size of a change, and the evidence for the limits in the
  `shipping-prs` skill, "Size the change before coding". Read it
  before changing those limits.
- [Renovate's auto-merge, release age, custom managers and commit author](renovate.md):
  how an update merges itself through GitHub, how long a release is held,
  how a regex manager finds a version, and who authors the hosted app's
  commits. Read it before changing `renovate.json5`.
- [GitHub repository rulesets, as the protection files use them](github-rulesets.md):
  what each bypass mode lets an actor do, and how to read the bypass the
  calling account holds. Read it before changing `.github/rulesets/` or
  `scripts/check_protection.py`.
- [How GitHub stacks pull requests](github-stacks.md): what makes a chain a
  stack and what happens to one that was never linked, the REST calls that
  list, create and extend stacks, what the `gh-stack` commands do, and how a
  stack merges and is rebased. Read it before opening, rebasing or merging
  a stack.
- [GitHub and git behaviour behind integration branches](github-integration-branches.md):
  when a closing keyword closes an issue on a base other than the default
  branch, what deleting a branch does to its pull requests, what each merge
  method keeps, and git's tools for reviewing merges and rebases. Read it
  before changing `docs/contribute/integration-branches.md` or
  `scripts/check_merge_method.py`.

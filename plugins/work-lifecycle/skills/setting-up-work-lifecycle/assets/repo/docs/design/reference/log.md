# Reference research log

## 2026-12-30

- Added [GitHub and git behaviour behind integration branches](github-integration-branches.md), taken over from the repository the other pages were written in, where it was researched on 2026-12-28 from GitHub's documentation and git's. Its two observations on closing keywords were made in another repository with the same merge settings. Not read again here.
- Extended [how GitHub stacks pull requests](github-stacks.md) with the base `gh stack link` and `gh stack init` give a stack, the parameters and results of the asynchronous merge call (from GitHub's OpenAPI description; not tried), and that a stack behind `main` has merged; [GitHub repository rulesets](github-rulesets.md) with the allowed merge methods and `do_not_enforce_on_create`; and [Renovate](renovate.md) with how it decides which branches to rebase, from its source. Their other claims were not read again, so their `verified` dates stay.
- Extended [claude-code-action](claude-code-action.md) with the action's `conclusion` output, which the review workflow now reads; what it holds when the action declines to sign in is marked unverified.
- Corrected four claims of [Pull request size and review effectiveness](pull-request-size.md) that did not say what their sources say: what SmartBear's page leaves out of the Cisco study, what Kudrjavets et al. write of medians with and without outliers and of earlier literature, and their finding on size and time to merge. The wording was checked against both sources on 2026-12-27, in the repository the page was ported from; none of the four changes a number the sizing rule uses.

## 2026-12-22

- Added [how GitHub stacks pull requests](github-stacks.md), from the `gh-stack` extension's documentation and source at 80b6d6e and the stacks of the repository this page was written in. Chained bases are not a stack until they are linked; an unlinked chain merges each pull request into the branch below. The REST calls to list, read, create and extend a stack work from a cloud agent session, where GraphQL, which the extension needs, is refused.

## 2026-12-17

- Extended [GitHub repository rulesets](github-rulesets.md) with code
  scanning merge protection, from GitHub's REST reference and its page
  of available rules.
- Extended [GitHub repository rulesets](github-rulesets.md) with pinning a
  required check to an app and strict status checks, and
  [Renovate](renovate.md) with `rebaseWhen`, read from Renovate's
  configuration options, for the strict check.
- Added [GitHub repository rulesets, as the protection files use them](github-rulesets.md)
  for the owner's bypass: the bypass modes from GitHub's REST
  reference and its guide to creating rulesets, and the live bypass read
  with `current_user_can_bypass`.

## 2026-12-16

- Extended [claude-code-action](claude-code-action.md) with the action's
  commits: the author it configures, the `Co-authored-by` trailer its prompt
  asks for. Read from `action.yml`,
  `git-config.ts` and `create-prompt/index.ts` at the
  pinned commit. No commit by the action exists on the repository this page was written in yet.
- New: [Pull request size and review effectiveness](pull-request-size.md),
  ported from markdown-vault-mcp (1f2cca556), where it was
  researched on 2026-10-17. Departures: this repository's dependents only,
  and no count of the sibling's directory.
- Then re-ran the refute pass on every claim against its source, so the
  page's verification is that of the repository this page was written in, and promoted it to
  `stable`. Read the Google, kernel, Chroma, Anthropic, Claude Code,
  SmartBear and LinearB pages, the arXiv HTML of Kudrjavets 2022, SWE-bench
  (v3), Multi-SWE-bench (v1) and SWE-Bench Pro (v2), and the PDFs of Bosu
  2015, the MSR-TR-2016-27 appendix, Sadowski 2018, Rigby and Bird 2013,
  Herzig 2013 and di Biase 2019. Corrected: Google's five ways to split
  (not four), its "often useful" planning advice and "typical response" to
  a very large CL, the file-deletion quote, the kernel's "two or more
  patches" and its series rule; Kudrjavets's figures and which data each
  quote describes; the MacLeod source, which is the report's appendix.
  Claude Code's best-practices page no longer says that performance
  degrades as context fills or that a one-sentence diff needs no plan, so
  that claim now quotes what the page says, and the rule no longer
  credits it with the one-sentence test. Graphite's post returned 404, so
  its figures are now `[unverified]`, beside the Cisco study's; the rule
  relies on neither. Next review: 2027-06-16.

## 2026-12-15

- Observed: [claude-code-action's subprocess isolation and Claude Code's
  sandbox](claude-code-action.md): the code-review skill does not
  follow REVIEW.md while the scrub is set, observed locally; why is marked
  unverified. The page's opening now says the workflows use neither the
  scrub nor the sandbox.
- Extended: [Renovate's auto-merge, release age, custom managers and commit
  author](renovate.md). Read `enabled` and `pruneStaleBranches`
  on the configuration options page; added the section Disabled updates.
  The refute pass re-read both entries.
- Observed: [Renovate's auto-merge, release age, custom managers and commit
  author](renovate.md), after the hosted app's first run on the merged
  stack. The `matchManagers: ['custom.regex']` claim,
  unverified until then, is now observed, and the auto-merge
  claim gained the run's pull requests as evidence.
- New: [claude-code-action's subprocess isolation and Claude Code's sandbox](claude-code-action.md).
  Read the action's `action.yml` and `docs/security.md` at the
  pinned commit and Claude Code's env-vars and sandbox-setup pages; observed
  the failure in two review runs. The refute pass re-read
  each sourced claim in the pages' Markdown and the action's source; the
  claim that the scrub alone requires the sandbox is marked unverified,
  because no page says so. Next review: 2027-06-15.
- New: [Renovate's auto-merge, release age, custom managers and commit
  author](renovate.md). Read Renovate's configuration
  options (`platformAutomerge`, `minimumReleaseAge`,
  `minimumReleaseAgeBehaviour`, `platformCommit`, `gitAuthor`,
  `enabledManagers`), the automerge and minimum-release-age pages, the regex
  manager, the npm datasource and the GitHub platform page; observed the
  author of the hosted app's commit. The refute pass narrowed two
  claims to what the pages say, and marked one unverified: that
  `matchManagers` matches `custom.regex`. Next review: 2027-06-15.

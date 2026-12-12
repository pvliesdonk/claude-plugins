# References behind the test-practice rules

These seven pages record published testing and CI practice, read from primary
sources, with every claim tagged `[source: id]` against the page's `sources`
frontmatter. They record practice, not any one project's choices. The two
skills, `writing-tests` and `setting-up-tests`, state rules; this index says
which page and section each rule rests on.

Provenance: written for `pvliesdonk/markdown-vault-mcp` (December 2026) and
taken from its `docs/design/reference/` at commit `7cb4e87`, with that
project's own sections and sentences removed.

Each page has a `stale_after` date in its frontmatter. A page past that date is
still the best record here: rely on it, and say in your answer or pull request
which page was past its date. Claims tagged `[unverified]` were not confirmed
against their source; say so when a decision rests on one.

## Pages

- [test-sizes-and-levels.md](test-sizes-and-levels.md): Google's test sizes and
  scopes, hermeticity, the pyramid and its rivals, the level at which to test a
  behaviour, contract and larger tests.
- [unit-test-design-and-doubles.md](unit-test-design-and-doubles.md): what a
  unit test is, Beck's test properties, test doubles, flaky tests.
- [pytest-test-design.md](pytest-test-design.md): layout, fixtures,
  parametrize, markers, warnings, isolation and order, xdist, timeouts.
- [python-property-and-coverage-testing.md](python-property-and-coverage-testing.md):
  Hypothesis, branch and diff coverage, mutation testing.
- [ci-pipeline-design.md](ci-pipeline-design.md): staging, feedback time,
  presubmit and postsubmit, test selection, version matrices, flaky tests in CI.
- [github-actions-ci-mechanics.md](github-actions-ci-mechanics.md): required
  checks and skipped jobs, concurrency, runners, caching, schedules.
- [openssf-best-practices-testing.md](openssf-best-practices-testing.md): the
  OpenSSF Best Practices badge criteria on tests, coverage and warnings.

## Rule to section

| Rule | Page § section |
|---|---|
| Test each condition once, at the lowest level that observes it | test-sizes-and-levels § The level at which to test a behaviour, and duplication across levels; § Integrated tests (Rainsberger) |
| Higher layers (facade, API, CLI) check only their own layer | test-sizes-and-levels § Test scope and the recommended mix (Google); § End-to-end tests and the feedback loop |
| Test a unit through its callers' interface, not its internals | unit-test-design-and-doubles § Writing unit tests (SWE at Google ch. 11-12, Vocke); § Properties of a test |
| Size by resources: small, medium, large | test-sizes-and-levels § Test size (Google); § Test size and timeout in Bazel; § Hermeticity |
| Mark sizes; fail a small test that leaves its process or thread | pytest-test-design § Markers, skip and xfail; test-sizes-and-levels § Test size (Google) |
| Large tests marked by what they use, run after merge | test-sizes-and-levels § Larger tests (SWE at Google ch. 14); ci-pipeline-design § Presubmit, postsubmit and land-time stages |
| Order of doubles: real, fake, stub, interaction check | unit-test-design-and-doubles § Test doubles |
| Each shared fake passes the real implementation's contract suite | test-sizes-and-levels § Integration and contract tests; unit-test-design-and-doubles § Test doubles |
| No sleeps, no wall-clock assertions; inject a clock | unit-test-design-and-doubles § Flaky tests; pytest-test-design § Hangs and timeouts |
| One branch or input class per parametrize case | pytest-test-design § Parametrize and subtests |
| Property tests for input-space behaviours; pin failures as examples | python-property-and-coverage-testing § Hypothesis: choosing properties; § Hypothesis: replaying failures |
| Example budgets and profiles per run | python-property-and-coverage-testing § Hypothesis: how many examples, and profiles |
| Regression test per bug fix, at the lowest reproducing level | openssf-best-practices-testing § Silver; test-sizes-and-levels § The level at which to test a behaviour |
| No leaked state; any order; parallel-safe | pytest-test-design § Isolation, test order and pytest-xdist; § Temporary files, patching and captured output |
| Warnings fail the run; filter only by name with a reason | pytest-test-design § Warnings as errors; openssf-best-practices-testing § Passing |
| A timeout bounds hangs | pytest-test-design § Hangs and timeouts |
| Quarantine a flaky test with a tracking issue rather than rerunning it | unit-test-design-and-doubles § Flaky tests; ci-pipeline-design § Flaky tests: quarantine, reruns and ownership |
| Coverage is a floor, met by tests of behaviour | python-property-and-coverage-testing § What coverage does and does not show; § Coverage measurement |
| Patch coverage on changed lines | python-property-and-coverage-testing § Diff coverage |
| Mutation testing as an optional trial | python-property-and-coverage-testing § Mutation testing |
| A written test policy for contributors | openssf-best-practices-testing § Passing; § Silver |
| Fast first stage on pull requests, the rest after merge | ci-pipeline-design § Pipeline staging; § Feedback time and the ten-minute build |
| Select tests by size, not by guessed impact | ci-pipeline-design § Test selection and test impact analysis |
| How GitHub Actions treats required, skipped and scheduled jobs | github-actions-ci-mechanics § Required checks, skipped jobs and skipped workflows; § Events and the tree each run tests |

Each page closes with "Disagreements between sources" and "Not covered": read
both before you present a rule as settled practice.

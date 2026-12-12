# Each piece, for a language other than Python

Read this when `SKILL.md` step 3 adopts pieces in a project that does not
use pytest. The plugin ships no code for other languages. Each capability
below is a requirement to rebuild with the project's test framework; build
only the pieces step 2 chose. The reasons behind each piece are in
[../writing-tests/references/index.md](../writing-tests/references/index.md).

Many frameworks have part of this already: JUnit 5 tags, Go build tags and
`testing.Short()`, Jest projects, Bazel's `size` attribute, Rust
`#[ignore]`. Use the framework's own mechanism where it exists, and build
only what it lacks.

## Size labels

Every test can carry one of `small`, `medium` or `large`, as a tag,
category, naming convention or build attribute, and the runner can select by
it. An unknown label fails the run, the equivalent of strict markers.

## Refuse I/O in a small test

While a `small` test runs, the runner or a test hook makes these fail the
test with a message naming the action and the remedy (mark it medium, or use
a double):

- starting a subprocess or child process;
- opening a network socket (local IPC sockets may stay allowed when the
  runtime needs them);
- starting a thread;
- sleeping.

Restore everything when the test ends, passed or failed. Where the language
cannot intercept a call, list it as a blind spot in the Testing section.
Disk access is the usual one.

## Require a size

An option, off by default, that fails the run for any test carrying no size
label, checked after the large-test marking below has run. Advise it on for
a new project; leave it off for an existing suite until every test is sized.

## Mark large tests by what they use

A configured list of fixtures, resources or labels whose use makes a test
large; the runner labels those tests `large` itself, so no large test is
left out of the pull-request selection by a forgotten label. A test that is
large by this rule and labelled `small` or `medium` fails the run.

## Quarantine with a tracking issue

A `quarantine` label that takes an issue number. Quarantined tests are left
out of default runs and selected by a scheduled run. A quarantine label with
no issue number fails the run.

## Scaled property-test budgets

When the project uses a property-testing library: a profile for the
scheduled run with about ten times the default examples, chosen by an
environment variable, and a helper that scales a test's own example cap by
the loaded profile, so a capped test also runs longer on the schedule.

## The rest

Random order, warnings or deprecations as errors, a per-test timeout that
bounds hangs, and a coverage floor exist in most ecosystems as runner flags
or plugins. Adopt them under the same conditions as in `SKILL.md` step 2. CI
selections follow [ci.md](ci.md), with the label expressions of the
project's runner.

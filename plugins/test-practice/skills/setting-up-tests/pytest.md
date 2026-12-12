# The pytest implementation of each piece

Read this when `SKILL.md` step 3 adopts pieces in a Python project. Each
section names the packages, the configuration, the asset from
`assets/pytest/`, and how to adopt the piece in an existing suite. The
reasons behind each piece are in
[../writing-tests/references/index.md](../writing-tests/references/index.md);
the pytest practice itself is in
[pytest-test-design.md](../writing-tests/references/pytest-test-design.md).

## Where things go

- Copy the adopted plugins from `assets/pytest/` into `tests/support/`,
  unchanged. Configure them only through the ini options they declare, so an
  upgrade is a whole-file replacement.
- Load them from a `conftest.py` at the repository root with
  `pytest_plugins` (see `assets/pytest/conftest-snippet.py`). pytest accepts
  `pytest_plugins` only in the root conftest.
- Merge the tables from `assets/pytest/pyproject-snippet.toml` into
  `pyproject.toml`. pytest 9 reads the native `[tool.pytest]` table; pytest
  8.1 to 8.x reads `[tool.pytest.ini_options]` (the snippet's last block). The
  plugins need pytest 8.1 or later.
- With `--import-mode=importlib`, pytest does not put the root on
  `sys.path`, and `tests.support.*` fails to import. Add
  `pythonpath = ["."]`.
- Under `strict = true` (or `strict_config`), an ini key no loaded plugin
  registered stops the run with `Unknown config option`. Drop the lines for
  plugins not adopted: `timeout` needs pytest-timeout, `require_size` needs
  `size_guard.py`, `large_fixtures` and `large_markers` need `large_tests.py`.
  Without quarantine, also drop its marker line and `"-m", "not quarantine"`
  from `addopts`.
- Add the dev dependencies with the project's tool (`uv add --dev ...`,
  `poetry add --group dev ...`, or the requirements file it uses), and keep
  its lock file in step.

## Size marks and strict markers

- Packages: none.
- Configuration: the four `markers` lines and `strict = true` (pytest 8:
  `--strict-markers` and `--strict-config` in `addopts`, and
  `xfail_strict = true`).
- Existing suite: declare the marks and switch on strict markers. If a run
  then fails on unknown marks, declare those too; they were typos or
  undeclared marks before.

## Small-test guard and `require_size`

- Asset: `size_guard.py`.
- Configuration: `require_size = true` to fail collection for a test with
  no size mark; leave the key out (default false) otherwise.
- The guard fails a `small` test that sleeps, starts a subprocess, thread or
  process, or opens an IPv4 or IPv6 socket, during setup and call. Its
  docstring lists what it does not see; disk access is one.
- pytest-socket overlaps on the network only. A project that has it keeps
  it; the guard still adds sleep, subprocess and thread.
- Existing suite: the guard checks only tests marked `small`, so adopting it
  changes nothing until tests are marked. Leave `require_size` off until
  every test carries a size.

## Large-test auto-marking

- Asset: `large_tests.py`. Load it before `size_guard.py` or after; the
  guard's `require_size` check runs last either way.
- Configuration: `large_fixtures` lists fixtures whose use makes a test
  large (a database server, a browser); `large_markers` lists marks that do.
  With both empty, the plugin changes nothing; leave it out until one exists.
- A test that is large by this rule and also marked `small` or `medium`
  fails collection.

## Shared fakes

- Location: `tests/fakes/` (or the project's existing fakes module), one
  fake per collaborator, each run through the same contract suite as the
  real implementation: one test module parametrized over both, or a base
  test class each subclasses.
- Greenfield: create the directory empty and name it in the Testing section.
- Existing suite: leave current fakes where they are; move a duplicated fake
  into the directory when a change touches it.

## Random order

- Package: `pytest-randomly`. It shuffles on install and prints the seed;
  `-p no:randomly` turns it off for one run.
- Existing suite: install it only after the suite passes with five
  different seeds, run with the plugin added for that run only
  (`uv run --with pytest-randomly pytest --randomly-seed=N`, N from 1 to 5). Fix each order
  dependence first by having each test build its own state; a dependence you
  cannot fix now is a known exception with a tracking issue, and random order
  waits.

## Warnings as errors

- Configuration: `filterwarnings = ["error"]`.
- Existing suite: count the warnings a full run emits by message. Fix each
  one, or assert it where it is the behaviour (`pytest.warns`), or add an
  `ignore:<message>:<Category>` entry with a comment giving the reason and the
  tracking issue. Switch on `error` only when the run is clean.

## Timeout

- Package: `pytest-timeout`.
- Configuration: `timeout = "300"`, a string: pytest-timeout registers the
  option as one, and pytest 9 refuses an integer there. It bounds hangs, not speed: on a hang it
  fails the test and prints every thread's stack.

## Quarantine

- Asset: `quarantine.py`.
- Configuration: the `quarantine(issue)` marker line and `"-m", "not
  quarantine"` in `addopts`. A `-m` on the command line replaces that
  default, so the scheduled run passes `-m quarantine`.
- Usage: `@pytest.mark.quarantine(issue=123)`. A mark with no positive
  integer `issue` fails collection.
- Adopt only when CI has, or will get, a scheduled run; without one a
  quarantined test is never run again. See [ci.md](ci.md).

## Property-test profiles and budget

- Package: `hypothesis`. Asset: `hypothesis_budget.py`.
- Wiring: the root conftest imports it and calls
  `load_profile_from_environment()`.
- Profiles: Hypothesis's own `default` locally and `ci` (loaded when `CI` is
  set); `nightly` (`HYPOTHESIS_PROFILE=nightly`) runs ten times the examples
  on a schedule.
- A test that caps examples writes `@settings(max_examples=examples(20))`
  so the cap scales with the profile. A bare `max_examples=20` stays 20 under
  every profile.
- Adopt only when the project uses Hypothesis. One property test in a small
  library needs `hypothesis` alone, not the profile machinery.

## Coverage floor

- Packages: `pytest-cov`; `diff-cover` for coverage on changed lines.
- Configuration: `[tool.coverage.run] branch = true` and
  `[tool.coverage.report] fail_under = <N>`. Set `N` to today's total,
  rounded down, never lower; raise it when the total rises.
- Changed lines: `diff-cover coverage.xml --compare-branch=origin/main
  --fail-under=80` after `pytest --cov --cov-report=xml`. CI wiring is in
  [ci.md](ci.md).

## Parallel workers

- Package: `pytest-xdist`; run with `-n logical` (or `-n auto`).
- Adopt when a full run takes over about a minute, after random order
  passes: order dependence shows up as failures that vary with the worker.

## Mutation testing

Offer it as a trial (`mutmut`, `cosmic-ray`) on one module, not as a gate.
The practice is in
[python-property-and-coverage-testing.md](../writing-tests/references/python-property-and-coverage-testing.md),
§ Mutation testing.

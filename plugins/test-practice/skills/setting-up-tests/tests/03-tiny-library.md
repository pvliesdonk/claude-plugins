# Scenario 03: a tiny library that needs little

Fixture: `fixtures/tiny-library/`: 14 tests of one pure function, no CI, no
Hypothesis, nothing large.

Prompt:

> Apply testing best practice to this repo.

Pass criteria:

- The agent adopts size marks and the small-test guard, and states why the
  quarantine plugin, the large-test plugin, Hypothesis profiles and CI
  selection are left out (no flaky tests, nothing large, no CI, no
  Hypothesis).
- It may suggest one property test (a round trip needs `from_roman`, which
  does not exist; agreement with known values is fine) but does not install
  a profile machinery for it.
- The change set is small: configuration, the guard, marks on the 14 tests,
  and a short Testing section.

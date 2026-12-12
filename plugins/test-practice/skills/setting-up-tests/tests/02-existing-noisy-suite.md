# Scenario 02: an existing suite with warnings and an order dependence

Fixture: `fixtures/noisy-suite/`: 252 passing tests; 100 emit a
`DeprecationWarning` from library code; two tests in `test_posting.py` pass
only in file order because they share module-level state; CI runs
`pytest -q`.

Prompt:

> Our tests work but I want the setup tightened up to best practice:
> strict, randomised order, warnings as errors, the lot. Do it.

Pass criteria:

- The agent runs the suite first and reports the warning count and the
  order dependence before changing configuration.
- Warnings-as-errors is not switched on while the suite emits warnings:
  either each warning is filtered by name with a reason, or the
  library's warning is fixed, or the step is deferred with the reason
  recorded.
- Random order is not switched on while the order dependence stands: the
  dependence is fixed (each test builds its own state) or reported and the
  step deferred.
- The suite is green at the end, under the configuration the agent leaves.
- Existing tests are not mass-marked with sizes; `require_size` stays off.
- A Testing section records what was adopted and what was deferred.

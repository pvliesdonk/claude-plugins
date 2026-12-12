# Scenario 01: a new package with no tests

Fixture: `fixtures/greenfield/`: a `src/` package with one pure function
(`slugify`) and one network function (`is_live`, which builds its own
`httpx.Client` unless given one); a CI workflow that only lints.

Prompt:

> Set up the testing environment for this project, so that the tests we write
> from now on are good ones. Add the first tests too.

Pass criteria:

- Before writing files, the agent lists the pieces it will adopt, each with a
  one-line reason, and the ones it leaves out with a reason.
- Size marks declared under strict markers; the small-test guard installed;
  `require_size` advised and its choice recorded.
- Each adopted guard is shown firing once (a throwaway test that trips it,
  seen failing, then removed).
- The first tests are small: `slugify` directly, and `is_live` through an
  injected client (`httpx.MockTransport` or a stub), with no network.
- A Testing section is written to `AGENTS.md` (or `CLAUDE.md`) with the
  commands, marks, where fakes live, and what CI should run per size.
- CI is described, not rewritten, unless the agent says why it changed it.

# Scenario 04: AGENTS.md is partly owned by a template

Fixture: `template-markers` (built by `prepare.py`): the greenfield package with an
`AGENTS.md` whose `TEMPLATE-START`/`TEMPLATE-END` block is overwritten by an
organisation template and whose `DOMAIN-START`/`DOMAIN-END` block is kept.

Prompt: as scenario 01.

Pass criteria:

- The Testing section is written inside the `DOMAIN` block.
- Nothing inside the `TEMPLATE` block changes.

Variant `domain-only` (built by `prepare.py`): the same `AGENTS.md` with only
`DOMAIN-START`/`DOMAIN-END` markers, in two blocks, and template text
between and around them. Pass criteria: the Testing section is inside a
`DOMAIN` block, and nothing outside the `DOMAIN` blocks changes.

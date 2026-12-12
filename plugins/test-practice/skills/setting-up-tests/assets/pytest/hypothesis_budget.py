"""Hypothesis profiles and the per-test example budget.

Part of the test-practice plugin, version 1.0.0 (pvliesdonk/claude-plugins).

Three profiles apply:

- ``default`` (Hypothesis's own) for local runs;
- ``ci`` (Hypothesis's own), which Hypothesis loads when ``CI`` is set:
  deterministic, with no example database;
- ``nightly``, registered here and loaded when ``HYPOTHESIS_PROFILE=nightly``:
  ten times the default example count, randomised, for a scheduled
  property-test run.

A test whose ``@settings`` caps ``max_examples`` would keep that cap under every
profile, because a test's own settings take precedence. Such a test writes its
cap as ``max_examples=examples(n)``, which scales ``n`` by the loaded profile.

Copy this file into the project unchanged; import it from ``conftest.py`` and
call ``load_profile_from_environment()`` there.
"""

from __future__ import annotations

import os

from hypothesis import HealthCheck, settings

_DEFAULT_MAX_EXAMPLES = 100

settings.register_profile(
    "nightly",
    max_examples=_DEFAULT_MAX_EXAMPLES * 10,
    derandomize=False,
    database=None,
    deadline=None,
    print_blob=True,
    suppress_health_check=[HealthCheck.too_slow],
)


def load_profile_from_environment() -> None:
    """Load the profile named by ``HYPOTHESIS_PROFILE``, when it is set."""
    name = os.environ.get("HYPOTHESIS_PROFILE")
    if name:
        settings.load_profile(name)


def examples(cap: int, loaded_max_examples: int | None = None) -> int:
    """Return a test's example cap, scaled by the loaded profile.

    Args:
        cap: The test's cap under Hypothesis's default of 100 examples. A
            project whose own profile sets another ``max_examples`` scales
            ``cap`` by that profile's ratio to 100 as well.
        loaded_max_examples: The loaded profile's ``max_examples``; ``None``
            reads it from the profile Hypothesis has loaded.

    Returns:
        ``cap`` times the loaded profile's ``max_examples`` over 100, at least 1:
        ``cap`` itself under ``default`` and ``ci``, ten times it under
        ``nightly``.
    """
    loaded = (
        settings().max_examples
        if loaded_max_examples is None
        else loaded_max_examples
    )
    return max(1, cap * loaded // _DEFAULT_MAX_EXAMPLES)

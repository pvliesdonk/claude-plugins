"""Root conftest.py that loads the test-practice pytest plugins.

test-practice plugin 1.0.0. The plugins live in ``tests/support/`` here; any
importable package works, as long as ``pytest_plugins`` names it. Drop the
lines for plugins the project did not adopt.
"""

from tests.support.hypothesis_budget import load_profile_from_environment

pytest_plugins = [
    "tests.support.large_tests",
    "tests.support.quarantine",
    "tests.support.size_guard",
]

load_profile_from_environment()

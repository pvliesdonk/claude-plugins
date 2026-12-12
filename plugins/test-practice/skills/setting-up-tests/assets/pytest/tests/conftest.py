"""Shared fixtures for the asset tests: an inner pytest project that can load the plugins."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

pytest_plugins = ["pytester"]

ASSETS = Path(__file__).resolve().parent.parent
# The asset tests import the plugins as top-level modules, as a project would
# after copying them.
sys.path.insert(0, str(ASSETS))

MARKERS = (
    "small: one process and one thread",
    "medium: one machine",
    "large: anything beyond one machine",
    "quarantine(issue): a flaky test, left out of default runs",
    "browser: drives a browser",
)


def write_ini(pytester: pytest.Pytester, *extra: str) -> None:
    """Write a pytest.ini declaring the size markers, plus *extra* lines."""
    markers = "\n".join(f"    {marker}" for marker in MARKERS)
    lines = "\n".join(extra)
    pytester.makeini(
        "[pytest]\naddopts = --strict-markers -p no:randomly -p no:cacheprovider\n"
        "asyncio_mode = auto\nasyncio_default_fixture_loop_scope = function\n"
        f"markers =\n{markers}\n{lines}\n"
    )


@pytest.fixture
def inner(pytester: pytest.Pytester) -> pytest.Pytester:
    """A pytester project that can import the asset plugins and declares the size markers."""
    pytester.syspathinsert(ASSETS)
    write_ini(pytester)
    return pytester

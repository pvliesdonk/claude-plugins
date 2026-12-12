"""Pytest plugin that marks the large tests by what they use.

Part of the test-practice plugin, version 1.0.0 (pvliesdonk/claude-plugins).

A large test needs more than one machine: a database server in a container, a
browser, a remote service. This plugin adds the ``large`` mark to every test
that requests a fixture listed in the ini option ``large_fixtures``, directly
or through another fixture, and to every test carrying a mark listed in
``large_markers``. No large test then needs a mark of its own, and a new one
cannot be left out of ``-m "not large"``.

A test that is large by this rule and also marked ``small`` or ``medium``
fails collection: its marks contradict what it uses.

With neither option set, the plugin changes nothing. Example configuration::

    [tool.pytest]
    large_fixtures = ["postgres_server"]
    large_markers = ["browser"]

Copy this file into the project unchanged and load it from ``conftest.py``
(``pytest_plugins``); configure it only through ini options, so a newer
version can replace it.
"""

from __future__ import annotations

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register the ``large_fixtures`` and ``large_markers`` ini options.

    Args:
        parser: The pytest option parser.
    """
    parser.addini(
        "large_fixtures",
        "fixtures whose use makes a test large",
        type="linelist",
        default=[],
    )
    parser.addini(
        "large_markers",
        "marks that make a test large",
        type="linelist",
        default=[],
    )


def is_large(item: pytest.Item) -> bool:
    """Return whether *item* is large by what it uses.

    Args:
        item: A collected test.

    Returns:
        ``True`` when the test requests a fixture listed in ``large_fixtures``
        or carries a mark listed in ``large_markers``.
    """
    fixtures = set(item.config.getini("large_fixtures"))
    markers = item.config.getini("large_markers")
    used = getattr(item, "fixturenames", ())
    return bool(fixtures.intersection(used)) or any(
        item.get_closest_marker(name) is not None for name in markers
    )


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Mark the large tests, and fail collection on a contradicting size.

    Runs first among the collection hooks, before ``-m`` deselects anything,
    so ``-m "not large"`` sees the marks this hook adds.

    Args:
        items: Every collected test.

    Raises:
        pytest.UsageError: When a large test is also marked ``small`` or
            ``medium``.
    """
    contradicting = []
    for item in items:
        if not is_large(item):
            continue
        if item.get_closest_marker("small") or item.get_closest_marker("medium"):
            contradicting.append(item.nodeid)
        item.add_marker(pytest.mark.large)
    if contradicting:
        raise pytest.UsageError(
            "these tests use a large fixture or marker (large_fixtures, "
            "large_markers), which makes them large, but are marked small or "
            "medium: " + ", ".join(contradicting)
        )

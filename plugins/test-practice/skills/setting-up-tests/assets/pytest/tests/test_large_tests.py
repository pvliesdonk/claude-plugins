"""Tests for the large-test plugin, ``large_tests.py``."""

from __future__ import annotations

import pytest

from conftest import write_ini

_CONFTEST = """import pytest

@pytest.fixture(scope="session")
def db_server():
    return "server"

@pytest.fixture
def db_schema(db_server):
    return "schema"
"""

_TESTS = """import pytest

def test_server(db_server):
    pass

def test_schema(db_schema):
    pass

@pytest.mark.browser
def test_browser():
    pass

def test_plain():
    pass
"""


def _configure(inner: pytest.Pytester, *extra: str) -> None:
    write_ini(inner, "large_fixtures = db_server", "large_markers = browser", *extra)
    inner.makeconftest(_CONFTEST)


def test_tests_using_a_listed_fixture_or_marker_are_large(
    inner: pytest.Pytester,
) -> None:
    _configure(inner)
    inner.makepyfile(_TESTS)

    large = inner.runpytest("-p", "large_tests", "-m", "large", "-v")
    rest = inner.runpytest("-p", "large_tests", "-m", "not large", "-v")

    large.assert_outcomes(passed=3)
    large.stdout.fnmatch_lines_random(
        ["*test_server PASSED*", "*test_schema PASSED*", "*test_browser PASSED*"]
    )
    rest.assert_outcomes(passed=1)
    rest.stdout.fnmatch_lines(["*test_plain PASSED*"])


@pytest.mark.parametrize("size", ["small", "medium"])
def test_a_large_test_marked_smaller_fails_collection(
    inner: pytest.Pytester, size: str
) -> None:
    _configure(inner)
    inner.makepyfile(
        f"import pytest\n\n@pytest.mark.{size}\ndef test_it(db_schema):\n    pass\n"
    )

    result = inner.runpytest("-p", "large_tests")

    assert result.ret == pytest.ExitCode.USAGE_ERROR
    result.stderr.fnmatch_lines(["*marked small or medium*test_it*"])


def test_without_configuration_the_plugin_changes_nothing(
    inner: pytest.Pytester,
) -> None:
    inner.makeconftest(_CONFTEST)
    inner.makepyfile(_TESTS)

    result = inner.runpytest("-p", "large_tests", "-m", "large")

    assert result.ret == pytest.ExitCode.NO_TESTS_COLLECTED


@pytest.mark.parametrize(
    "order",
    [("size_guard", "large_tests"), ("large_tests", "size_guard")],
    ids=["guard-first", "large-first"],
)
def test_require_size_counts_a_fixture_made_large_test_as_sized(
    inner: pytest.Pytester, order: tuple[str, str]
) -> None:
    _configure(inner, "require_size = true")
    inner.makepyfile("def test_it(db_schema):\n    pass\n")

    result = inner.runpytest("-p", order[0], "-p", order[1])

    result.assert_outcomes(passed=1)

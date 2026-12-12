"""Tests for the quarantine plugin, ``quarantine.py``."""

from __future__ import annotations

import pytest

_PLUGIN = ("-p", "quarantine")


@pytest.mark.parametrize(
    "mark",
    [
        "@pytest.mark.quarantine",
        "@pytest.mark.quarantine(issue=0)",
        "@pytest.mark.quarantine(issue='12')",
        "@pytest.mark.quarantine(issue=True)",
    ],
    ids=["no-issue", "not-positive", "not-an-int", "a-bool"],
)
def test_a_quarantine_mark_without_a_tracking_issue_fails_collection(
    inner: pytest.Pytester, mark: str
) -> None:
    inner.makepyfile(f"import pytest\n\n{mark}\ndef test_it():\n    pass\n")

    result = inner.runpytest(*_PLUGIN)

    assert result.ret == pytest.ExitCode.USAGE_ERROR
    result.stderr.fnmatch_lines(["*must name their tracking issue*test_it*"])


def test_a_bare_mark_fails_even_when_the_run_deselects_it(
    inner: pytest.Pytester,
) -> None:
    inner.makepyfile(
        "import pytest\n\n@pytest.mark.quarantine\ndef test_it():\n    pass\n"
    )

    result = inner.runpytest(*_PLUGIN, "-m", "not quarantine")

    assert result.ret == pytest.ExitCode.USAGE_ERROR
    result.stderr.fnmatch_lines(["*must name their tracking issue*test_it*"])


def test_a_quarantine_mark_with_a_tracking_issue_runs_when_selected(
    inner: pytest.Pytester,
) -> None:
    inner.makepyfile(
        "import pytest\n\n@pytest.mark.quarantine(issue=12)\ndef test_it():\n    pass\n"
    )

    result = inner.runpytest(*_PLUGIN, "-m", "quarantine")

    result.assert_outcomes(passed=1)

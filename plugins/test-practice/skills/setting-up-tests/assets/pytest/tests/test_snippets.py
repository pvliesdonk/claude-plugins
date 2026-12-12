"""The configuration snippets wire the four plugins into a fresh project."""

from __future__ import annotations

import shutil

import pytest
import tomllib
from conftest import ASSETS

PLUGINS = ("size_guard", "quarantine", "large_tests", "hypothesis_budget")
VERSION_LINE = (
    "Part of the test-practice plugin, version 1.0.0 (pvliesdonk/claude-plugins)."
)
# The test environment has no pytest-timeout or pytest-randomly; with strict
# configuration an unknown ini key is an error, so the project copy drops the
# timeout line. Every other line is used as written.
_UNINSTALLED = ("timeout",)


def _project(pytester: pytest.Pytester) -> pytest.Pytester:
    support = pytester.path / "tests" / "support"
    support.mkdir(parents=True)
    (pytester.path / "tests" / "__init__.py").write_text("")
    (support / "__init__.py").write_text("")
    for name in PLUGINS:
        shutil.copy(ASSETS / f"{name}.py", support / f"{name}.py")
    snippet = (ASSETS / "pyproject-snippet.toml").read_text()
    kept = [
        line
        for line in snippet.splitlines()
        if not line.split("=")[0].strip() in _UNINSTALLED
    ]
    (pytester.path / "pyproject.toml").write_text("\n".join(kept) + "\n")
    shutil.copy(ASSETS / "conftest-snippet.py", pytester.path / "conftest.py")
    return pytester


def _run(project: pytest.Pytester, *args: str) -> pytest.RunResult:
    return project.runpytest("-p", "no:asyncio", "-p", "no:randomly", *args)


def test_snippet_configuration_enforces_every_guard(pytester: pytest.Pytester) -> None:
    project = _project(pytester)
    tests = project.path / "tests"

    (tests / "test_flaky.py").write_text(
        "import pytest\n\n@pytest.mark.small\n@pytest.mark.quarantine\n"
        "def test_flaky():\n    pass\n"
    )
    bare_quarantine = _run(project)
    assert bare_quarantine.ret == pytest.ExitCode.USAGE_ERROR
    bare_quarantine.stderr.fnmatch_lines(["*must name their tracking issue*"])

    (tests / "test_flaky.py").write_text(
        "import pytest\n\n@pytest.mark.small\n@pytest.mark.quarantine(issue=7)\n"
        "def test_flaky():\n    pass\n"
    )
    (tests / "test_unsized.py").write_text("def test_unsized():\n    pass\n")
    unsized = _run(project)
    assert unsized.ret == pytest.ExitCode.USAGE_ERROR
    unsized.stderr.fnmatch_lines(["*tests without a size mark*test_unsized*"])

    (tests / "test_unsized.py").write_text(
        "import time\nimport pytest\n\n@pytest.mark.small\n"
        "def test_sleeps():\n    time.sleep(0)\n"
    )
    guarded = _run(project, "-v")
    guarded.assert_outcomes(failed=1, deselected=1)
    guarded.stdout.fnmatch_lines(["*small test slept (time.sleep)*"])


def test_snippet_turns_warnings_into_errors(pytester: pytest.Pytester) -> None:
    project = _project(pytester)
    (project.path / "tests" / "test_warns.py").write_text(
        "import warnings\nimport pytest\n\n@pytest.mark.small\n"
        "def test_warns():\n    warnings.warn('stale', DeprecationWarning)\n"
    )

    result = _run(project)

    result.assert_outcomes(failed=1)


def test_snippet_is_valid_toml() -> None:
    config = tomllib.loads((ASSETS / "pyproject-snippet.toml").read_text())

    pytest_config = config["tool"]["pytest"]
    assert pytest_config["strict"] is True
    assert pytest_config["require_size"] is True
    assert pytest_config["addopts"][-2:] == ["-m", "not quarantine"]


@pytest.mark.parametrize("name", PLUGINS)
def test_assets_carry_the_version_line(name: str) -> None:
    assert VERSION_LINE in (ASSETS / f"{name}.py").read_text()

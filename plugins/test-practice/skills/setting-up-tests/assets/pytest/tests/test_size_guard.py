"""Tests for the small-test guard, ``size_guard.py``."""

from __future__ import annotations

import multiprocessing.process
import os
import socket
import subprocess
import threading
import time

import pytest

from conftest import write_ini

_GUARD = ("-p", "size_guard")

# Captured at import, before any guarded phase runs.
_ORIGINALS = {
    "subprocess.Popen.__init__": subprocess.Popen.__init__,
    "socket.socket.__init__": socket.socket.__init__,
    "socket.socket.connect": socket.socket.connect,
    "socket.socket.connect_ex": socket.socket.connect_ex,
    "threading.Thread.start": threading.Thread.start,
    "time.sleep": time.sleep,
    "os.system": os.system,
    "multiprocessing.process.BaseProcess.start": (
        multiprocessing.process.BaseProcess.start
    ),
}


def _current() -> dict[str, object]:
    return {
        "subprocess.Popen.__init__": subprocess.Popen.__init__,
        "socket.socket.__init__": socket.socket.__init__,
        "socket.socket.connect": socket.socket.connect,
        "socket.socket.connect_ex": socket.socket.connect_ex,
        "threading.Thread.start": threading.Thread.start,
        "time.sleep": time.sleep,
        "os.system": os.system,
        "multiprocessing.process.BaseProcess.start": (
            multiprocessing.process.BaseProcess.start
        ),
    }


_PROHIBITED = {
    "subprocess": (
        "subprocess.run(['true'])",
        "started a subprocess (subprocess.Popen)",
    ),
    "os_system": ("os.system('true')", "started a subprocess (os.system)"),
    "inet_socket": (
        "socket.socket(socket.AF_INET, socket.SOCK_STREAM).close()",
        "opened a network socket",
    ),
    "inet6_socket": (
        "socket.socket(socket.AF_INET6, socket.SOCK_STREAM).close()",
        "opened a network socket",
    ),
    "thread": (
        "threading.Thread(target=lambda: None).start()",
        "started a thread (threading.Thread.start)",
    ),
    "sleep": ("time.sleep(0)", "slept (time.sleep)"),
    # Under the forkserver start method (Linux default from Python 3.14) a
    # process starts without os.fork, so the guard must refuse it itself.
    "multiprocessing": (
        "p = multiprocessing.Process(target=print); p.start(); p.join()",
        "started a subprocess (multiprocessing.Process.start)",
    ),
}

_IMPORTS = (
    "import multiprocessing, os, socket, subprocess, threading, time\nimport pytest\n"
)


@pytest.mark.parametrize("action", sorted(_PROHIBITED))
def test_small_test_fails_on_prohibited_action(
    inner: pytest.Pytester, action: str
) -> None:
    statement, message = _PROHIBITED[action]
    inner.makepyfile(
        f"{_IMPORTS}\n@pytest.mark.small\ndef test_it():\n    {statement}\n"
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(failed=1)
    result.stdout.fnmatch_lines([f"*small test {message}*"])
    assert _current() == _ORIGINALS


def _host_has_ipv6() -> bool:
    try:
        socket.socket(socket.AF_INET6, socket.SOCK_STREAM).close()
    except OSError:
        return False
    return True


def test_unmarked_and_medium_tests_may_do_prohibited_actions(
    inner: pytest.Pytester,
) -> None:
    # The unguarded run really opens each socket, so a host without IPv6
    # cannot run that one statement; the guarded tests never reach the kernel.
    body = "".join(
        f"    {statement}\n"
        for name, (statement, _) in _PROHIBITED.items()
        if name != "inet6_socket" or _host_has_ipv6()
    )
    inner.makepyfile(
        f"{_IMPORTS}\ndef test_unmarked():\n{body}\n"
        f"@pytest.mark.medium\ndef test_medium():\n{body}"
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(passed=2)


def test_connecting_an_existing_network_socket_fails(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        f"""{_IMPORTS}
SOCK = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def teardown_module():
    SOCK.close()

@pytest.mark.small
def test_it():
    SOCK.connect_ex(("127.0.0.1", 9))
"""
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(failed=1)
    result.stdout.fnmatch_lines(["*small test connected a network socket*"])


def test_violation_in_fixture_setup_errors_the_test(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        f"""{_IMPORTS}
@pytest.fixture
def napping():
    time.sleep(0)

@pytest.mark.small
def test_it(napping):
    pass
"""
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(errors=1)
    result.stdout.fnmatch_lines(["*small test slept (time.sleep)*"])


def test_threads_already_running_are_not_refused(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        f"""{_IMPORTS}
GO = threading.Event()
SLEPT = []

def worker():
    GO.wait(5)
    time.sleep(0)
    SLEPT.append(True)

WORKER = threading.Thread(target=worker)
WORKER.start()

@pytest.mark.small
def test_it():
    GO.set()
    WORKER.join(5)
    assert SLEPT == [True]
"""
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(passed=1)


def test_catching_exception_does_not_hide_a_violation(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        f"""{_IMPORTS}
@pytest.mark.small
def test_it():
    try:
        time.sleep(0)
    except Exception:
        pass
"""
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(failed=1)


def test_small_tests_that_stay_in_process_pass(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        f"""{_IMPORTS}
import asyncio

@pytest.mark.small
def test_computation():
    assert sorted([3, 1, 2]) == [1, 2, 3]

@pytest.mark.small
def test_unix_socket():
    socket.socket(socket.AF_UNIX, socket.SOCK_STREAM).close()

@pytest.mark.small
def test_unix_socket_pair():
    left, right = socket.socketpair()
    left.close()
    right.close()

@pytest.mark.small
async def test_event_loop():
    await asyncio.sleep(0)
    assert asyncio.get_running_loop().is_running()
"""
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(passed=4)


def test_loopback_socket_pair_is_allowed(inner: pytest.Pytester) -> None:
    # On Windows socket.socketpair is CPython's loopback TCP fallback, and
    # asyncio's event loop opens one for its self-pipe. Simulate it here.
    inner.makepyfile(
        f"""{_IMPORTS}
import asyncio

_NATIVE = socket.socketpair
socket.socketpair = socket._fallback_socketpair

def teardown_module():
    socket.socketpair = _NATIVE

@pytest.mark.small
def test_pair():
    left, right = socket.socketpair()
    left.close()
    right.close()

@pytest.mark.small
def test_event_loop():
    asyncio.run(asyncio.sleep(0))

@pytest.mark.small
def test_other_sockets_still_refused():
    socket.socket(socket.AF_INET, socket.SOCK_STREAM).close()
"""
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(passed=2, failed=1)
    result.stdout.fnmatch_lines(
        ["*_ test_other_sockets_still_refused _*", "*opened a network socket*"]
    )


def test_guard_restores_originals_between_tests(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        f"""{_IMPORTS}
ORIGINAL_SLEEP = time.sleep
ORIGINAL_START = threading.Thread.start

@pytest.mark.small
def test_a_violates():
    time.sleep(0)

def test_b_sees_originals():
    assert time.sleep is ORIGINAL_SLEEP
    assert threading.Thread.start is ORIGINAL_START
"""
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(failed=1, passed=1)
    assert _current() == _ORIGINALS


@pytest.mark.parametrize(
    ("selection", "selected"),
    [
        ("small", ["test_small"]),
        ("not large", ["test_small", "test_medium", "test_unmarked"]),
    ],
)
def test_size_markers_select_tests(
    inner: pytest.Pytester, selection: str, selected: list[str]
) -> None:
    inner.makepyfile(
        """import pytest

@pytest.mark.small
def test_small():
    pass

def test_medium():
    pass

@pytest.mark.large
def test_large():
    pass

def test_unmarked():
    pass
"""
    )

    result = inner.runpytest(*_GUARD, "-m", selection, "--collect-only", "-q")

    collected = [line.rsplit("::", 1)[1] for line in result.outlines if "::" in line]
    assert collected == selected


def _require_size(inner: pytest.Pytester) -> None:
    write_ini(inner, "require_size = true")


def test_require_size_fails_collection_for_unmarked_tests(
    inner: pytest.Pytester,
) -> None:
    _require_size(inner)
    inner.makepyfile(
        "import pytest\n@pytest.mark.small\ndef test_sized():\n    pass\n\ndef test_bare():\n    pass\n"
    )

    result = inner.runpytest(*_GUARD)

    assert result.ret == pytest.ExitCode.USAGE_ERROR
    result.stderr.fnmatch_lines(
        ["*tests without a size mark (small, medium or large):*test_bare*"]
    )
    assert "test_sized" not in result.stderr.str()


def test_require_size_checks_tests_that_m_deselects(inner: pytest.Pytester) -> None:
    _require_size(inner)
    inner.makepyfile(
        "import pytest\n@pytest.mark.small\ndef test_sized():\n    pass\n\n"
        "def test_bare():\n    pass\n"
    )

    result = inner.runpytest(*_GUARD, "-m", "small")

    assert result.ret == pytest.ExitCode.USAGE_ERROR
    result.stderr.fnmatch_lines(["*tests without a size mark*test_bare*"])


def test_require_size_is_off_by_default(inner: pytest.Pytester) -> None:
    inner.makepyfile("def test_bare():\n    pass\n")

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(passed=1)


@pytest.mark.parametrize(
    "source",
    [
        "import pytest\npytestmark = pytest.mark.small\ndef test_x():\n    pass\n",
        "import pytest\n@pytest.mark.medium\nclass TestX:\n    def test_x(self):\n        pass\n",
        "import pytest\n@pytest.mark.parametrize('n', [pytest.param(1, marks=pytest.mark.small)])\ndef test_x(n):\n    pass\n",
    ],
    ids=["module", "class", "param"],
)
def test_inherited_size_marks_satisfy_require_size(
    inner: pytest.Pytester, source: str
) -> None:
    _require_size(inner)
    inner.makepyfile(source)

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(passed=1)


def test_module_level_small_mark_is_guarded(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        "import time\nimport pytest\npytestmark = pytest.mark.small\ndef test_x():\n    time.sleep(0)\n"
    )

    result = inner.runpytest(*_GUARD)

    result.assert_outcomes(failed=1)
    result.stdout.fnmatch_lines(["*small test slept (time.sleep)*"])


def test_failure_message_names_the_remedy(inner: pytest.Pytester) -> None:
    inner.makepyfile(
        "import time\nimport pytest\n@pytest.mark.small\ndef test_x():\n    time.sleep(0)\n"
    )

    result = inner.runpytest(*_GUARD)

    result.stdout.fnmatch_lines(
        ["*mark the test medium, or replace the collaborator with a test double*"]
    )

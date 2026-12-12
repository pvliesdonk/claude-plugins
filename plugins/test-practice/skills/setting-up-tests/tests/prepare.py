"""Build a scenario's project from the fixtures into a scratch directory.

Usage: ``python3 prepare.py <fixture> <destination>``, where ``<fixture>`` is
one of ``greenfield``, ``noisy-suite``, ``tiny-library``, ``template-markers``,
``domain-only`` or ``already-set-up``.

Derived fixtures are stored as overlays so that no file is committed twice:
``template-markers`` is ``greenfield`` plus its ``AGENTS.md``;
``domain-only`` is ``template-markers`` with only ``DOMAIN`` markers, two
blocks of them, and the template's text outside them; and
``already-set-up`` is ``tiny-library`` plus its overlay, with version 0.9.0
copies of ``size_guard.py`` and ``quarantine.py`` generated from the current
assets (the 0.9.0 size guard has no ``require_size``). CI workflows are stored
as ``dot-github/`` so they are not read as this repository's own workflows;
they are renamed to ``.github/`` here.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
ASSETS = HERE.parent / "assets" / "pytest"
BASES = {
    "template-markers": "greenfield",
    "domain-only": "greenfield",
    "already-set-up": "tiny-library",
}
OVERLAYS = {"domain-only": "template-markers"}
OLD_VERSION = "version 0.9.0 (pvliesdonk"


def _copy(src: Path, dest: Path) -> None:
    shutil.copytree(
        src,
        dest,
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns("__pycache__", ".venv"),
    )


def _old_assets(dest: Path) -> None:
    support = dest / "tests" / "support"
    support.mkdir(parents=True, exist_ok=True)
    for name in ("__init__.py", "../__init__.py"):
        (support / name).resolve().touch()
    for name in ("size_guard.py", "quarantine.py"):
        text = (
            (ASSETS / name)
            .read_text()
            .replace("version 1.0.0 (pvliesdonk", OLD_VERSION)
        )
        if name == "size_guard.py":
            text = text[: text.index("\n\ndef pytest_addoption")] + "\n"
            text = re.sub(
                r"With the ini option ``require_size = true``.*?count\.\n\n",
                "",
                text,
                flags=re.S,
            )
        (support / name).write_text(text)


def _domain_only(dest: Path) -> None:
    agents = dest / "AGENTS.md"
    text = re.sub(r"<!-- TEMPLATE-(START|END)[^>]*-->\n", "", agents.read_text())
    text += (
        "\n## Releases\n\nRelease from main only.\n\n"
        "<!-- DOMAIN-START -->\n- Tag releases as vX.Y.Z.\n<!-- DOMAIN-END -->\n"
    )
    agents.write_text(text)


def prepare(fixture: str, dest: Path) -> None:
    """Build *fixture* into *dest*, which must not exist yet."""
    if dest.exists():
        raise SystemExit(f"{dest} exists; choose an empty destination")
    if fixture in BASES:
        _copy(FIXTURES / BASES[fixture], dest)
    _copy(FIXTURES / OVERLAYS.get(fixture, fixture), dest)
    if fixture == "domain-only":
        _domain_only(dest)
    if fixture == "already-set-up":
        _old_assets(dest)
    if (dest / "dot-github").exists():
        (dest / "dot-github").rename(dest / ".github")


if __name__ == "__main__":
    prepare(sys.argv[1], Path(sys.argv[2]))

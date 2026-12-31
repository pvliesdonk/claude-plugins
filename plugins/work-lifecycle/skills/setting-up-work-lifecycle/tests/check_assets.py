"""Hold the assets of the install skill to the rules of the plugin's design.

The files under ``assets/repo/`` are copies that an install puts into another
repository unchanged. This script reports what must not be in them: a term or
an issue number of the repository they came from, a path that names nothing
after an install, a fact slot the manifest does not list, a file that does not
parse, a file whose name makes a tool act on it where it is stored, an asset
that lacks its description of a kind of model, and the name of a Claude, GPT
or Gemini model. It also holds the plugin's hook to the two descriptions.

Usage, from the root of the catalogue::

    uv run --with pyyaml python <this file>                  # check
    uv run --with pyyaml python <this file> --assemble DIR   # build the tree

Exit status 1 with one line per finding (``path:line: message``), else 0.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import TYPE_CHECKING

import yaml

if TYPE_CHECKING:
    from collections.abc import Iterator

SKILL = Path(__file__).resolve().parents[1]
PLUGIN = SKILL.parents[1]
ASSETS = SKILL / "assets" / "repo"
MANIFEST = SKILL / "manifest.md"
FIXTURES = SKILL / "tests" / "fixtures"

# Terms that name something of the source repository, or a thing the kit does
# not install. Any letter case counts.
FOREIGN_TERMS = (
    "whatshisname",
    "rpg-tracker",
    "rpg_tracker",
    "ontology",
    "threat-model",
    "svelte",
    "client/",
    "compose.yaml",
    "writing-tests",
    "changing-the-api",
    "sign-off",
    "Signed-off",
    "REUSE",
    "CPY001",
    "OpenSSF",
    "Scorecard",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "GOVERNANCE.md",
    "library-skills",
)

# (path, term) pairs that stay, each with the reason.
EXCEPTIONS = frozenset(
    {
        # Upstream's own page, docs/security.md in claude-code-action, matched
        # because letter case is ignored.
        ("docs/design/reference/claude-code-action.md", "SECURITY.md"),
        ("docs/design/reference/log.md", "SECURITY.md"),
        # A file of Renovate's source, reuse.ts, in a source's title and URL.
        ("docs/design/reference/renovate.md", "REUSE"),
        # An issue of anthropics/claude-code-action that says when the setting
        # beside it can go.
        ("dot-github/workflows/claude-code-review.yml", "#1499"),
        ("dot-github/workflows/claude.yml", "#1499"),
        # Example issue numbers in the commands and conventions shown there.
        (".agents/skills/roadmapping/references/gitlab.md", "#17"),
        (".agents/skills/roadmapping/references/gitlab.md", "#42"),
    }
)

# Paths a copied file may name although the kit does not install them.
ALLOWED_ABSENT = frozenset(
    {
        # The project creates these itself.
        "docs/superpowers/",
        "docs/superpowers/specs/",
        "README.md",
        # Example paths, in the reference skill's marker table and template.
        "tests/fixtures/",
        "tests/x.py",
        # A file of claude-code-action, named by its path there.
        "docs/security.md",
    }
)

# The two descriptions of a kind of model, and the assets that each carry
# theirs word for word. docs/contribute/lifecycle.md holds both, in one table.
MODEL_PHRASES = {
    "the most capable model you can run, "
    "the one you keep for the hardest and longest-running work": (
        "docs/contribute/lifecycle.md",
        ".agents/skills/roadmapping/SKILL.md",
    ),
    "a model for complex, multi-step coding work on its own, "
    "not one meant for lighter, well-scoped tasks": (
        "docs/contribute/lifecycle.md",
        "AGENTS.asset.md",
        ".agents/skills/refining/SKILL.md",
        ".agents/skills/self-reviewing/SKILL.md",
        ".agents/skills/shipping-prs/SKILL.md",
        ".agents/skills/stacking-prs/SKILL.md",
    ),
}

# The plugin's hook says which Claude Code model each description means, so
# it carries both, word for word, each with its model: the aliases below, in
# the order of MODEL_PHRASES.
HOOK = "hooks/model-kinds.sh"
HOOK_MODELS = ("fable", "opus")

GRILLING = ".agents/skills/grilling/SKILL.md"
GRILLING_SHA256 = "f0596f6b01bf15857a2f237f1243cb70e38663d6bf44f13955c83fb0263ca5bb"

CLAUDE_MD = (
    "@AGENTS.md\n\nProject instructions live in `AGENTS.md` (domain content between its "
    "`DOMAIN-START` / `DOMAIN-END` markers). This file is only the import; "
    "put content in `AGENTS.md`.\n"
)

# "REUSE" is matched as a whole word, so that "reused" passes.
_TERM_RES = {
    term: re.compile(rf"\b{term}\b" if term == "REUSE" else re.escape(term), re.IGNORECASE)
    for term in FOREIGN_TERMS
}
# A target in backticks, also when the line breaks inside it (in a comment,
# the next line's marker stands between), and a workflow's or hook's `run:`.
_MAKE_RE = re.compile(r"(?:`|\brun: )make[\s#/]+[a-z]")
_ISSUE_RE = re.compile(r"#\d+")
# The kit describes a kind of model and names none, so that it holds for any
# coding agent. The list holds the names an author is likely to write, not
# every model's; a version may follow the name directly, as in "opus5".
_MODEL_NAME_RE = re.compile(
    r"(?<![a-z])(?:fable|opus|sonnet|haiku|gpt|gemini)(?![a-z])", re.IGNORECASE
)
_SLOT_RE = re.compile(r"@@FILL:(?P<name>[^@]*)@@")
_FENCED_RE = re.compile(r"^\s*```.*?^\s*```", re.MULTILINE | re.DOTALL)
_SPAN_RE = re.compile(r"`(?P<text>[^`]+)`")
# The lookbehind keeps `tests/scripts/x.py` from being read as `scripts/x.py`.
_PATH_RE = re.compile(
    r"(?<![\w/.-])(?:\.github|\.agents|\.lefthook|docs|scripts|tests)/[^\s`'\"(),;:|]*"
)
_MODULE_RE = re.compile(r"-m (?P<module>scripts\.\w+)")
_LINK_RE = re.compile(r"\]\((?P<target>[^)\s#]+)(?:#[^)]*)?\)")
_PLACEHOLDER_RE = re.compile(r"[<*]|\bN+\b")


def installed_name(stored: str) -> str:
    """Give the path a stored file has in the target repository."""
    if stored == "AGENTS.asset.md":
        return "AGENTS.md"
    if stored.startswith("dot-github/"):
        return ".github/" + stored.removeprefix("dot-github/")
    return stored


def assemble(dest: Path) -> None:
    """Build the installed tree in ``dest``, as an install would leave it.

    Args:
        dest: A directory that does not exist yet, or is empty.
    """
    for path in _files(ASSETS):
        target = dest / installed_name(_relative(path, ASSETS))
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    (dest / "CLAUDE.md").write_text(CLAUDE_MD, encoding="utf-8")
    links = dest / ".claude" / "skills"
    links.mkdir(parents=True)
    for skill in sorted((dest / ".agents" / "skills").iterdir()):
        (links / skill.name).symlink_to(Path("../../.agents/skills") / skill.name)
    subprocess.run(["git", "init", "--quiet", str(dest)], check=True)


def problems(root: Path) -> list[str]:
    """Run every check.

    Args:
        root: The directory that holds the stored assets.

    Returns:
        One line per finding, ``path:line: check: message``.
    """
    return [
        *live_names(PLUGIN),
        *foreign_terms(root),
        *issue_numbers(root),
        *dangling_paths(root),
        *slots(root, MANIFEST),
        *unparsable(root),
        *changed_grilling(root),
        *model_phrases(root),
        *hook_phrases(PLUGIN),
        *model_names(root),
    ]


def live_names(plugin: Path) -> list[str]:
    """Report names that agents or GitHub act on wherever they are stored.

    The test fixtures may hold an ``AGENTS.md`` and a ``.github/``, but no
    ``CLAUDE.md``.
    """
    found = []
    for path in sorted(plugin.rglob("*")):
        fixture = path.is_relative_to(FIXTURES)
        live = path.name == "AGENTS.md" or (path.name == ".github" and path.is_dir())
        if path.name == "CLAUDE.md" or (live and not fixture):
            found.append(f"{_relative(path, plugin)}:1: live names: a tool acts on this name")
    return found


def foreign_terms(root: Path) -> list[str]:
    """Report terms of the source repository, and `make` targets."""
    found = []
    for name, text in _texts(root):
        for term, pattern in _TERM_RES.items():
            if (name, term) not in EXCEPTIONS:
                found += [
                    f"{name}:{_line(text, match.start())}: foreign terms: {term}"
                    for match in pattern.finditer(text)
                ]
        found += [
            f"{name}:{_line(text, match.start())}: foreign terms: a make target"
            for match in _MAKE_RE.finditer(text)
        ]
    return found


def issue_numbers(root: Path) -> list[str]:
    """Report issue and pull-request numbers; placeholders such as #N pass."""
    return [
        f"{name}:{_line(text, match.start())}: issue numbers: {match.group()}"
        for name, text in _texts(root)
        for match in _ISSUE_RE.finditer(text)
        if (name, match.group()) not in EXCEPTIONS
    ]


def model_phrases(root: Path) -> list[str]:
    """Report an asset that lacks its description of a kind of model.

    Line breaks and letter case are ignored.
    """
    found = []
    for phrase, names in MODEL_PHRASES.items():
        for name in names:
            path = root / name
            text = path.read_text(encoding="utf-8") if path.is_file() else ""
            if phrase.lower() not in " ".join(text.split()).lower():
                found.append(f'{name}:1: model phrases: lacks "{phrase}"')
    return found


def hook_phrases(plugin: Path) -> list[str]:
    """Report a description that the plugin's hook lacks or maps to another model."""
    path = plugin / HOOK
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    flat = " ".join(text.split()).lower()
    return [
        f"{HOOK}:1: model phrases: lacks \"'{phrase}' is the model {model}\""
        for phrase, model in zip(MODEL_PHRASES, HOOK_MODELS, strict=True)
        if f"'{phrase}' is the model {model}".lower() not in flat
    ]


def model_names(root: Path) -> list[str]:
    """Report a Claude, GPT or Gemini model's name: the kit only describes a kind."""
    return [
        f"{name}:{_line(text, match.start())}: model names: {match.group()}"
        for name, text in _texts(root)
        for match in _MODEL_NAME_RE.finditer(text)
    ]


def dangling_paths(root: Path) -> list[str]:
    """Report paths and relative links that name nothing in the installed tree."""
    installed = _installed_paths(root)
    found = []
    for name, text in _texts(root):
        found += [
            f"{name}:{line}: dangling paths: {path}"
            for line, path in _named_paths(name, text)
            if not _PLACEHOLDER_RE.search(path)
            and path not in ALLOWED_ABSENT
            and path.rstrip("/") not in installed
        ]
    return found


def slots(root: Path, manifest: Path) -> list[str]:
    """Compare the fact slots in the assets with the manifest's table."""
    rows = _slot_rows(manifest)
    used = set()
    found = []
    for name, text in _texts(root):
        for match in _SLOT_RE.finditer(text):
            used.add(match["name"])
            if match["name"] not in rows:
                where = f"{name}:{_line(text, match.start())}"
                found.append(f"{where}: slots: {match['name']} is not in the manifest")
    found += [
        f"{manifest.name}:{line}: slots: {slot} is used nowhere"
        for slot, line in rows.items()
        if slot not in used
    ]
    return found


def unparsable(root: Path) -> list[str]:
    """Report JSON, TOML and YAML files that do not parse."""
    parsers = {".json": json.loads, ".toml": tomllib.loads, ".yml": yaml.safe_load}
    found = []
    for name, text in _texts(root):
        parse = parsers.get(Path(name).suffix)
        if parse is None:
            continue
        try:
            parse(text)
        except (ValueError, yaml.YAMLError) as error:
            reason = " ".join(str(error).split())
            found.append(f"{name}:1: parsing: {reason}")
    return found


def changed_grilling(root: Path) -> list[str]:
    """Report a `grilling` skill that is not the exact copy it has to be."""
    skill = root / GRILLING
    if not skill.is_file():
        return [f"{GRILLING}:1: grilling: the file is missing"]
    digest = hashlib.sha256(skill.read_bytes()).hexdigest()
    if digest == GRILLING_SHA256:
        return []
    return [f"{GRILLING}:1: grilling: sha256 is {digest}, not {GRILLING_SHA256}"]


def _named_paths(name: str, text: str) -> Iterator[tuple[int, str]]:
    """Yield the line and path of every reference a file makes to the tree.

    A workflow is searched whole, comments included. A Markdown file is
    searched in its code spans, its code blocks and its relative links. Other
    files are not searched: the scripts' tests name paths they make up.
    """
    if name.startswith("dot-github/workflows/"):
        yield from _paths_in(text, text, 0)
        return
    if not name.endswith(".md"):
        return
    for match in _FENCED_RE.finditer(text):
        yield from _paths_in(match.group(), text, match.start())
    # Blanked, not removed, so that positions stay those of the file.
    prose = _FENCED_RE.sub(lambda match: re.sub(r"[^\n]", " ", match.group()), text)
    for match in _SPAN_RE.finditer(prose):
        yield from _paths_in(match["text"], text, match.start("text"))
    for match in _LINK_RE.finditer(prose):
        if "://" not in match["target"]:
            yield _line(text, match.start()), _resolve(name, match["target"])


def _paths_in(part: str, text: str, offset: int) -> Iterator[tuple[int, str]]:
    """Yield the paths and script modules named in one part of a file."""
    for match in _PATH_RE.finditer(part):
        yield _line(text, offset + match.start()), match.group().rstrip(".")
    for match in _MODULE_RE.finditer(part):
        path = match["module"].replace(".", "/") + ".py"
        yield _line(text, offset + match.start()), path


def _resolve(name: str, target: str) -> str:
    """Resolve a relative link of a file to a path from the repository's root.

    A link that climbs above the root is returned as written, which names
    nothing in the tree.
    """
    parts: list[str] = []
    for part in (Path(installed_name(name)).parent / target).parts:
        if part == "..":
            if not parts:
                return target
            parts.pop()
        else:
            parts.append(part)
    return "/".join(parts)


def _installed_paths(root: Path) -> set[str]:
    """Every file and directory of the installed tree, from its root."""
    paths = {"CLAUDE.md"}
    for path in _files(root):
        name = Path(installed_name(_relative(path, root)))
        paths.add(name.as_posix())
        paths.update(parent.as_posix() for parent in name.parents)
    return paths


def _slot_rows(manifest: Path) -> dict[str, int]:
    """Read the slot names of the "Fact slots" table, with their lines."""
    if not manifest.is_file():
        return {}
    rows: dict[str, int] = {}
    inside = False
    for number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), start=1):
        if line.startswith("## "):
            inside = line == "## Fact slots"
        elif inside and line.startswith("|"):
            first = line.split("|")[1]
            rows.update(dict.fromkeys(re.findall(r"`([^`]+)`", first), number))
    return rows


def _texts(root: Path) -> Iterator[tuple[str, str]]:
    """Yield the stored path and the text of every asset."""
    for path in _files(root):
        yield _relative(path, root), path.read_text(encoding="utf-8")


def _files(root: Path) -> list[Path]:
    return sorted(
        path for path in root.rglob("*") if path.is_file() and "__pycache__" not in path.parts
    )


def _relative(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _line(text: str, position: int) -> int:
    return text.count("\n", 0, position) + 1


def main() -> int:
    """Check the assets, or assemble the installed tree."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--assemble", type=Path, metavar="DIR", help="build the installed tree")
    args = parser.parse_args()
    if args.assemble is not None:
        assemble(args.assemble)
        return 0
    found = problems(ASSETS)
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

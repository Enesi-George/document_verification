"""Repository health checks.

These keep the Phase 0 foundation intact: governance files are present,
documentation links resolve, and the licence rules from ADR 0003 hold.
"""

import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "NOTICE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "SUPPORT.md",
    "CHANGELOG.md",
    ".env.example",
    "docs/architecture/overview.md",
    "docs/security/threat-model.md",
    "docs/supported-formats.md",
]

# Copyleft packages that must not enter the default (Apache-2.0) build.
FORBIDDEN_DEPENDENCIES = {"pymupdf", "fitz", "pymupdfb"}

LINK_PATTERN = re.compile(r"\]\(([^)\s]+)\)")


@pytest.mark.parametrize("relative_path", REQUIRED_FILES)
def test_required_file_exists(relative_path: str) -> None:
    path = ROOT / relative_path
    assert path.is_file(), f"missing {relative_path}"
    assert path.stat().st_size > 0, f"{relative_path} is empty"


def test_licence_is_apache_2() -> None:
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "Apache License" in text
    assert "Version 2.0, January 2004" in text


def test_no_forbidden_copyleft_dependencies() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    declared = list(project.get("dependencies", []))
    for extra in project.get("optional-dependencies", {}).values():
        declared.extend(extra)
    names = {re.split(r"[<>=!~\[; ]", dep, maxsplit=1)[0].strip().lower() for dep in declared}
    assert not names & FORBIDDEN_DEPENDENCIES, (
        f"forbidden dependency found: {names & FORBIDDEN_DEPENDENCIES} (see ADR 0003)"
    )


def _markdown_files() -> list[Path]:
    return [
        path
        for path in ROOT.rglob("*.md")
        if not any(
            part in {"venv", "node_modules"} or (part.startswith(".") and part != ".github")
            for part in path.relative_to(ROOT).parts[:-1]
        )
    ]


@pytest.mark.parametrize("md_file", _markdown_files(), ids=lambda p: str(p.relative_to(ROOT)))
def test_relative_markdown_links_resolve(md_file: Path) -> None:
    text = md_file.read_text(encoding="utf-8")
    broken = []
    for target in LINK_PATTERN.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = target.split("#", 1)[0]
        if path_part and not (md_file.parent / path_part).exists():
            broken.append(target)
    assert not broken, f"broken links in {md_file.relative_to(ROOT)}: {broken}"

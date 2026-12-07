#!/usr/bin/env python3
"""Validate required docs, local Markdown links, and task dependency references."""

from __future__ import annotations
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = [
    "README.md", "INSTRUCTIONS.md", "docs/CHANGELOG.md",
    ".github/CONTRIBUTING.md", ".github/CODE_OF_CONDUCT.md", ".github/SECURITY.md",
    "docs/README.md", "docs/AGENTIC.md", "docs/PLANNING.md", "docs/ROADMAP.md",
    "docs/TASKS.md", "docs/ARCHITECTURE.md", "docs/FEATURES.md", "docs/QUALITY.md",
    "docs/RESEARCH.md", "docs/RELEASES.md", "docs/SESSIONS.md", "docs/MEMORY.md",
    "docs/KNOWLEDGE.md", "docs/adr/README.md",
    "docs/tasks/phase-11-scale-and-ecosystem.md",
    "docs/tasks/phase-12-continuous-operations-and-evolution.md",
]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
TASK = re.compile(r"^### (SC-\d{4})\b", re.MULTILINE)
DEPENDENCY = re.compile(r"^- \*\*Dependencies:\*\* (.+)$", re.MULTILINE)


def validate_links(errors: list[str]) -> None:
    for markdown in ROOT.rglob("*.md"):
        if any(part in {".git", "target", "node_modules"} for part in markdown.parts):
            continue
        content = markdown.read_text(encoding="utf-8")
        for raw in LINK.findall(content):
            target = raw.strip().split()[0].strip("<>")
            if not target or target.startswith("#") or target.startswith("//"):
                continue
            parsed = urlsplit(target)
            if parsed.scheme:
                continue
            local = target.split("#", 1)[0].split("?", 1)[0]
            if not local:
                continue
            candidate = (markdown.parent / local).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                errors.append(f"{markdown.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not candidate.exists():
                errors.append(f"{markdown.relative_to(ROOT)}: broken local link: {target}")


def validate_task_graph(errors: list[str]) -> None:
    task_files = sorted((ROOT / "docs/tasks").glob("phase-*.md"))
    known: set[str] = set()
    references: list[tuple[str, str, str]] = []
    for path in task_files:
        content = path.read_text(encoding="utf-8")
        ids = TASK.findall(content)
        for task_id in ids:
            if task_id in known:
                errors.append(f"{path.relative_to(ROOT)}: duplicate task ID: {task_id}")
            known.add(task_id)
        blocks = re.split(r"(?=^### SC-\d{4}\b)", content, flags=re.MULTILINE)
        for block in blocks[1:]:
            task_match = TASK.search(block)
            dep_match = DEPENDENCY.search(block)
            if not task_match or not dep_match:
                continue
            for dependency in re.findall(r"SC-\d{4}", dep_match.group(1)):
                references.append((task_match.group(1), dependency, str(path.relative_to(ROOT))))
    for task_id, dependency, file_name in references:
        if dependency not in known:
            errors.append(f"{file_name}: {task_id} references missing dependency {dependency}")


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")
    validate_links(errors)
    validate_task_graph(errors)
    if errors:
        print("\n".join(errors))
        return 1
    print("Required documentation, local links and task dependency references are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

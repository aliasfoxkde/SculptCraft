#!/usr/bin/env python3
"""Validate required repository docs and local Markdown links."""

from __future__ import annotations
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = [
    "README.md", "INSTRUCTIONS.md", "CHANGELOG.md", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "SECURITY.md", "docs/README.md", "docs/PLANNING.md",
    "docs/ROADMAP.md", "docs/TASKS.md", "docs/ARCHITECTURE.md", "docs/FEATURES.md",
    "docs/QUALITY.md", "docs/RESEARCH.md", "docs/RELEASES.md", "docs/SESSIONS.md",
    "docs/MEMORY.md", "docs/KNOWLEDGE.md",
]
LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")

def main() -> int:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")
    for md in ROOT.rglob("*.md"):
        if any(part in {".git", "target", "node_modules"} for part in md.parts):
            continue
        content = md.read_text(encoding="utf-8")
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
            candidate = (md.parent / local).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                errors.append(f"{md.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not candidate.exists():
                errors.append(f"{md.relative_to(ROOT)}: broken local link: {target}")
    if errors:
        print("\n".join(errors))
        return 1
    print("Documentation baseline and local Markdown links are valid.")
    return 0

if __name__ == "__main__":
    sys.exit(main())

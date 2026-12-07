#!/usr/bin/env python3
"""Classify changed paths into the smallest safe CI validation scopes."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import PurePosixPath

DOC_SUFFIXES = (".md", ".mdx", ".rst", ".adoc")
DOC_ROOT_FILES = {
    "LICENSE", "LICENSE.txt", "COPYING", "NOTICE", "AUTHORS",
    "CONTRIBUTING", "CODE_OF_CONDUCT",
}
AUTOMATION_ROOTS = (".github/", "tools/ci/")
AUTOMATION_FILES = {".editorconfig", ".gitattributes", ".gitignore"}
RUST_EXACT = {
    "Cargo.toml", "Cargo.lock", "rust-toolchain", "rust-toolchain.toml",
    "rustfmt.toml", ".rustfmt.toml", "clippy.toml", "deny.toml",
}
RUST_CONFIG_ROOTS = (".cargo/",)
RUST_SUFFIXES = (".rs",)


def classify_paths(paths: list[str], force_all: bool = False) -> dict[str, bool]:
    """Return docs, automation, Rust, and conservative fallback flags."""
    docs = automation = rust = unknown = False
    for path in paths:
        # Git path output already uses forward slashes. Do not strip leading
        # dots: .github/ and .cargo/ are meaningful scope prefixes.
        name = PurePosixPath(path).name
        lower = path.lower()
        is_docs = (
            path.startswith("docs/")
            or lower.endswith(DOC_SUFFIXES)
            or name in DOC_ROOT_FILES
        )
        is_automation = path.startswith(AUTOMATION_ROOTS) or path in AUTOMATION_FILES
        is_rust = (
            path in RUST_EXACT
            or path.endswith("/Cargo.toml")
            or lower.endswith(RUST_SUFFIXES)
            or name == "build.rs"
            or path.startswith(RUST_CONFIG_ROOTS)
        )
        docs = docs or is_docs
        automation = automation or is_automation
        rust = rust or is_rust
        if not (is_docs or is_automation or is_rust):
            unknown = True

    # Empty/uncertain diffs and unclassified paths must not silently skip checks.
    full = force_all or not paths or unknown
    return {
        "docs_changed": docs,
        "automation_changed": automation,
        "rust_changed": rust,
        "full_validation": full,
    }


def _git_diff_paths(base: str, head: str) -> list[str] | None:
    check = subprocess.run(
        ["git", "cat-file", "-e", f"{base}^{{commit}}"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if check.returncode != 0:
        return None
    result = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", f"{base}...{head}"],
        check=True,
        capture_output=True,
        text=True,
    )
    return [path for path in result.stdout.splitlines() if path]


def changed_paths() -> list[str]:
    base = os.environ.get("DIFF_BASE", "").strip()
    head = os.environ.get("DIFF_HEAD", "HEAD").strip() or "HEAD"
    if base and set(base) != {"0"}:
        paths = _git_diff_paths(base, head)
        if paths is not None:
            return paths

    # A first push to a new branch must compare against the default branch,
    # not merely inspect the newest commit.
    default_branch = os.environ.get("DEFAULT_BRANCH", "").strip()
    if default_branch:
        paths = _git_diff_paths(f"origin/{default_branch}", head)
        if paths is not None:
            return paths

    result = subprocess.run(
        ["git", "diff-tree", "--root", "--no-commit-id", "--name-only", "-r", head],
        check=True,
        capture_output=True,
        text=True,
    )
    return [path for path in result.stdout.splitlines() if path]


def main() -> int:
    paths = changed_paths()
    force_all = os.environ.get("FORCE_ALL", "").lower() in {"1", "true", "yes"}
    scopes = classify_paths(paths, force_all=force_all)
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as stream:
            for key, value in scopes.items():
                stream.write(f"{key}={str(value).lower()}\n")
    print(f"Changed paths ({len(paths)}):")
    for path in paths:
        print(f"  {path}")
    for key, value in scopes.items():
        print(f"{key}={str(value).lower()}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"change detection failed: {exc}", file=sys.stderr)
        sys.exit(2)

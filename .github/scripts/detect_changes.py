#!/usr/bin/env python3
"""Emit low-cost CI change scopes for the current push or pull request."""

from __future__ import annotations
import os
import subprocess
import sys

RUST_EXACT = {
    "Cargo.toml", "Cargo.lock", "rust-toolchain", "rust-toolchain.toml",
    "rustfmt.toml", ".rustfmt.toml", "clippy.toml", "deny.toml",
}
RUST_SUFFIXES = (".rs",)
RUST_PREFIXES = ("src/", "crates/", "benches/", "tests/", "examples/")
DOC_SUFFIXES = (".md", ".mdx", ".rst")
DOC_PREFIXES = ("docs/", ".github/")

def changed_paths() -> list[str]:
    base = os.environ.get("DIFF_BASE", "").strip()
    head = os.environ.get("DIFF_HEAD", "HEAD").strip() or "HEAD"
    if base and set(base) != {"0"}:
        check = subprocess.run(
            ["git", "cat-file", "-e", f"{base}^{{commit}}"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
        )
        if check.returncode == 0:
            result = subprocess.run(
                ["git", "diff", "--name-only", f"{base}...{head}"],
                check=True, capture_output=True, text=True,
            )
            return [p for p in result.stdout.splitlines() if p]
    result = subprocess.run(
        ["git", "diff-tree", "--root", "--no-commit-id", "--name-only", "-r", head],
        check=True, capture_output=True, text=True,
    )
    return [p for p in result.stdout.splitlines() if p]

def main() -> int:
    paths = changed_paths()
    docs = any(p.endswith(DOC_SUFFIXES) or p.startswith(DOC_PREFIXES) for p in paths)
    rust = any(
        p in RUST_EXACT or p.endswith(RUST_SUFFIXES) or p.endswith("/Cargo.toml")
        or p == "build.rs" or p.endswith("/build.rs") or p.startswith(RUST_PREFIXES)
        for p in paths
    )
    output = os.environ.get("GITHUB_OUTPUT")
    values = {"docs_changed": str(docs).lower(), "rust_changed": str(rust).lower()}
    if output:
        with open(output, "a", encoding="utf-8") as stream:
            for key, value in values.items():
                stream.write(f"{key}={value}\n")
    print(f"Changed paths ({len(paths)}):")
    for path in paths:
        print(f"  {path}")
    for key, value in values.items():
        print(f"{key}={value}")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"change detection failed: {exc}", file=sys.stderr)
        sys.exit(2)

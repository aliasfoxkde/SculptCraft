#!/usr/bin/env python3
"""Run Rust checks only for packages affected by changed Rust files and dependants."""

from __future__ import annotations
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd()
ROOT_ALL = {"Cargo.lock", "rust-toolchain", "rust-toolchain.toml", ".cargo/config.toml"}

def _git_diff_paths(base: str, head: str) -> list[str] | None:
    exists = subprocess.run(
        ["git", "cat-file", "-e", f"{base}^{{commit}}"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
    )
    if exists.returncode != 0:
        return None
    result = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", f"{base}...{head}"],
        check=True, capture_output=True, text=True,
    )
    return [path for path in result.stdout.splitlines() if path]


def git_changed_paths() -> list[str]:
    base = os.environ.get("DIFF_BASE", "").strip()
    head = os.environ.get("DIFF_HEAD", "HEAD").strip() or "HEAD"
    if base and set(base) != {"0"}:
        paths = _git_diff_paths(base, head)
        if paths is not None:
            return paths

    default_branch = os.environ.get("DEFAULT_BRANCH", "").strip()
    if default_branch:
        paths = _git_diff_paths(f"origin/{default_branch}", head)
        if paths is not None:
            return paths

    result = subprocess.run(
        ["git", "diff-tree", "--root", "--no-commit-id", "--name-only", "-r", head],
        check=True, capture_output=True, text=True,
    )
    return [path for path in result.stdout.splitlines() if path]

def cargo_metadata() -> dict:
    result = subprocess.run(
        ["cargo", "metadata", "--format-version", "1"],
        check=True, capture_output=True, text=True,
    )
    return json.loads(result.stdout)

def affected_packages(metadata: dict, changed: list[str]) -> list[dict]:
    packages = metadata["packages"]
    workspace_ids = set(metadata.get("workspace_members", []))
    workspace = [p for p in packages if p["id"] in workspace_ids]
    roots = {p["id"]: Path(p["manifest_path"]).resolve().parent for p in workspace}
    all_ids = set(roots)
    selected: set[str] = set()

    for rel in changed:
        path = (ROOT / rel).resolve()
        if rel in ROOT_ALL or rel == "Cargo.toml" or rel.startswith(".cargo/"):
            return sorted(workspace, key=lambda p: p["name"])
        matches = [pid for pid, package_root in roots.items()
                   if path == package_root or package_root in path.parents]
        if matches:
            selected.update(matches)
        elif rel.endswith(".rs") or rel.endswith("/Cargo.toml") or rel.endswith("/build.rs"):
            # Unknown Rust/workspace files are conservatively treated as workspace-wide.
            return sorted(workspace, key=lambda p: p["name"])

    if not selected:
        return sorted(workspace, key=lambda p: p["name"])

    # Include reverse dependencies so public/internal contract changes test their consumers.
    reverse: dict[str, set[str]] = {pid: set() for pid in all_ids}
    resolve = metadata.get("resolve") or {}
    nodes = resolve.get("nodes") or []
    if nodes:
        for node in nodes:
            owner = node["id"]
            for dependency in node.get("deps", []):
                dep = dependency.get("pkg")
                if dep in reverse and owner in all_ids:
                    reverse[dep].add(owner)
    else:
        # Fallback for metadata providers that omit resolved package nodes.
        by_path = {root: pid for pid, root in roots.items()}
        for package in workspace:
            owner = package["id"]
            for dependency in package.get("dependencies", []):
                dep_path = dependency.get("path")
                if dep_path:
                    target = (Path(dep_path) / "Cargo.toml").resolve().parent
                    dep_id = by_path.get(target)
                    if dep_id:
                        reverse[dep_id].add(owner)

    queue = list(selected)
    while queue:
        current = queue.pop()
        for dependent in reverse.get(current, set()):
            if dependent not in selected:
                selected.add(dependent)
                queue.append(dependent)

    return sorted((p for p in workspace if p["id"] in selected), key=lambda p: p["name"])

def run(command: list[str]) -> None:
    print("$ " + " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)

def main() -> int:
    if not (ROOT / "Cargo.toml").exists():
        print("No Cargo workspace exists; Rust implementation checks are deferred.")
        return 0
    changed = git_changed_paths()
    metadata = cargo_metadata()
    selected = affected_packages(metadata, changed)
    if not selected:
        print("No workspace packages were affected.")
        return 0
    names = [package["name"] for package in selected]
    print("Affected packages (including reverse dependants): " + ", ".join(names))
    package_args: list[str] = []
    for name in names:
        package_args.extend(["--package", name])
    run(["cargo", "fmt", *package_args, "--", "--check"])
    run(["cargo", "clippy", *package_args, "--all-targets", "--all-features", "--", "-D", "warnings"])
    run(["cargo", "test", *package_args, "--all-targets", "--all-features"])
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as exc:
        sys.exit(exc.returncode or 1)
    except (OSError, ValueError, KeyError) as exc:
        print(f"affected Cargo validation failed: {exc}", file=sys.stderr)
        sys.exit(2)

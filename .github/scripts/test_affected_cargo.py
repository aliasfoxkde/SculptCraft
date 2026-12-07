#!/usr/bin/env python3
"""Unit tests for Cargo affected-package and reverse-dependency selection."""

from __future__ import annotations
import unittest
from pathlib import Path

import run_affected_cargo as selector


class AffectedCargoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        selector.ROOT = Path.cwd().resolve()
        cls.packages = [
            {
                "id": "core-id",
                "name": "sculptcraft-core",
                "manifest_path": str(selector.ROOT / "crates/core/Cargo.toml"),
                "dependencies": [],
            },
            {
                "id": "mesh-id",
                "name": "sculptcraft-mesh",
                "manifest_path": str(selector.ROOT / "crates/mesh/Cargo.toml"),
                "dependencies": [{"path": str(selector.ROOT / "crates/core")}],
            },
            {
                "id": "ui-id",
                "name": "sculptcraft-ui",
                "manifest_path": str(selector.ROOT / "crates/ui/Cargo.toml"),
                "dependencies": [{"path": str(selector.ROOT / "crates/core")}],
            },
            {
                "id": "app-id",
                "name": "sculptcraft-app",
                "manifest_path": str(selector.ROOT / "crates/app/Cargo.toml"),
                "dependencies": [{"path": str(selector.ROOT / "crates/mesh")}],
            },
        ]
        cls.metadata = {
            "packages": cls.packages,
            "workspace_members": ["core-id", "mesh-id", "ui-id", "app-id"],
            "resolve": {
                "nodes": [
                    {"id": "core-id", "deps": []},
                    {"id": "mesh-id", "deps": [{"pkg": "core-id"}]},
                    {"id": "ui-id", "deps": [{"pkg": "core-id"}]},
                    {"id": "app-id", "deps": [{"pkg": "mesh-id"}]},
                ]
            },
        }

    def selected(self, changed: list[str]) -> list[str]:
        result = selector.affected_packages(self.metadata, changed)
        return [package["name"] for package in result]

    def test_core_change_includes_all_reverse_dependants(self) -> None:
        self.assertEqual(
            self.selected(["crates/core/src/lib.rs"]),
            ["sculptcraft-app", "sculptcraft-core", "sculptcraft-mesh", "sculptcraft-ui"],
        )

    def test_mesh_change_includes_app_but_not_unrelated_ui(self) -> None:
        self.assertEqual(
            self.selected(["crates/mesh/src/lib.rs"]),
            ["sculptcraft-app", "sculptcraft-mesh"],
        )

    def test_package_manifest_change_selects_package_and_consumers(self) -> None:
        self.assertEqual(
            self.selected(["crates/mesh/Cargo.toml"]),
            ["sculptcraft-app", "sculptcraft-mesh"],
        )

    def test_workspace_manifest_or_lockfile_selects_all(self) -> None:
        expected = ["sculptcraft-app", "sculptcraft-core", "sculptcraft-mesh", "sculptcraft-ui"]
        self.assertEqual(self.selected(["Cargo.toml"]), expected)
        self.assertEqual(self.selected(["Cargo.lock"]), expected)

    def test_unmapped_rust_source_falls_back_to_all(self) -> None:
        expected = ["sculptcraft-app", "sculptcraft-core", "sculptcraft-mesh", "sculptcraft-ui"]
        self.assertEqual(self.selected(["tools/generator.rs"]), expected)


if __name__ == "__main__":
    unittest.main()

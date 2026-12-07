#!/usr/bin/env python3
"""Regression tests for CI path-to-scope classification."""

from __future__ import annotations

import unittest

from detect_changes import classify_paths


class ChangedScopeTests(unittest.TestCase):
    def test_markdown_only_runs_docs_scope(self) -> None:
        self.assertEqual(classify_paths(["docs/ROADMAP.md", "README.md"]), {
            "docs_changed": True, "automation_changed": False,
            "rust_changed": False, "full_validation": False,
        })

    def test_docs_and_rust_changes_keep_both_scopes(self) -> None:
        scopes = classify_paths(["docs/QUALITY.md", "crates/mesh/src/lib.rs"])
        self.assertTrue(scopes["docs_changed"])
        self.assertTrue(scopes["rust_changed"])
        self.assertFalse(scopes["automation_changed"])
        self.assertFalse(scopes["full_validation"])

    def test_workflow_change_is_automation_not_documentation(self) -> None:
        self.assertEqual(classify_paths([".github/workflows/ci.yml"]), {
            "docs_changed": False, "automation_changed": True,
            "rust_changed": False, "full_validation": False,
        })

    def test_ci_helper_change_runs_automation_validation(self) -> None:
        scopes = classify_paths([".github/scripts/detect_changes.py"])
        self.assertTrue(scopes["automation_changed"])
        self.assertFalse(scopes["docs_changed"])
        self.assertFalse(scopes["rust_changed"])

    def test_nested_cargo_manifest_is_rust(self) -> None:
        scopes = classify_paths(["crates/mesh/Cargo.toml"])
        self.assertTrue(scopes["rust_changed"])
        self.assertFalse(scopes["full_validation"])

    def test_toolchain_and_cargo_config_are_rust(self) -> None:
        scopes = classify_paths(["rust-toolchain.toml", ".cargo/config.toml"])
        self.assertTrue(scopes["rust_changed"])
        self.assertFalse(scopes["full_validation"])

    def test_unknown_asset_uses_conservative_full_validation(self) -> None:
        self.assertTrue(classify_paths(["assets/brushes/default.brush"])["full_validation"])

    def test_empty_diff_uses_conservative_full_validation(self) -> None:
        self.assertTrue(classify_paths([])["full_validation"])

    def test_manual_full_validation_overrides_scopes(self) -> None:
        scopes = classify_paths(["docs/README.md"], force_all=True)
        self.assertTrue(scopes["full_validation"])
        self.assertTrue(scopes["docs_changed"])


if __name__ == "__main__":
    unittest.main()

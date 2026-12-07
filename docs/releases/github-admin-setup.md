# GitHub Administration Checklist

This is an owner checklist. Repository file/branch operations do not automatically configure rulesets, repository security toggles or Actions environments. These settings are not claimed configured.

## Baseline observed 2026-12-07
- aliasfoxkde/SculptCraft is public; default branch main.
- Main branch-protection API returned protected=false.
- Initial tree contained README.md and LICENSE only; root license is Apache-2.0.
- Planning branch adds documentation, templates, CODEOWNERS, Dependabot and CI.
- Previous CI run #2 passed docs-validation, rust-quality job wrapper and required-gate. Rust commands were skipped because no Cargo workspace existed.

## Main ruleset
Require PRs, required-gate status check after first successful run, conversation resolution, linear/squash policy, and block force pushes/deletion. Signed commits if signing is ready. Limit bypass to documented emergency route. Require code-owner review for security/release paths when there are multiple maintainers.

During solo-maintainer phase, one mandatory approving review may block progress. Keep checks and PR policy strict; increase reviewer count when maintainers join. A draft PR waiting for review must not prevent agents from continuing independent implementation on a properly stacked branch.

## Repository/security features
Enable Issues/Discussions when ready; private vulnerability reporting; Dependabot alerts/security updates; secret scanning/push protection where available; dependency graph and CodeQL when source exists. Restrict Actions to approved, SHA-pinned actions. Squash merge and auto-delete head branches. Topics: rust, 3d-sculpting, 3d-modeling, wgpu, wasm, sdf, voxel, ai, mcp, cli, plugins. Add homepage only when demo verified.

## Environments
Create preview/staging/production; restrict deploy refs; scope secrets; require human approval for stable production promotion where supported. Add labels/milestones and a Projects board for leaf-task execution. Use parent SC IDs in issues and child task IDs for actual assignments.

## Required checks
Start docs-validation and required-gate. Rust job uses package-aware checks and reverse-dependent selection once a Cargo workspace exists. Add coverage-core, security-audit, dependency/license, fuzz/nightly and platform-smoke jobs as capabilities exist. Stable check names must report deterministic outcomes.

## Maintenance
Weekly Dependabot triage; quarterly ruleset/token/environment audit; remove stale access; inspect Actions artifacts/retention; recheck release claims before launch.

# GitHub Administration Checklist

This is a manual owner checklist. Available GitHub connector actions can inspect/write repo files and branches, but do not expose changes to rulesets, repo feature toggles, Actions environments or security switches. These settings are not claimed configured.

## Baseline observed 2026-12-07
- aliasfoxkde/SculptCraft is public; default branch main.
- Main branch-protection API returned protected=false.
- Initial tree contained README.md and LICENSE only.
- Root license Apache-2.0.
- This branch adds docs CI, templates, CODEOWNERS and Dependabot; first workflow result remains unverified.

## Main ruleset
Require PRs, required-gate status after first successful run, conversation resolution, linear/squash policy, and block force pushes/deletion. Signed commits if signing is ready. Limit bypass to documented emergency route. Require code-owner review for security/release paths when there are multiple maintainers.

During solo-maintainer phase, one mandatory approving review may block progress. Keep checks/PR policy strict and increase reviewer count when maintainers join.

## Repository/security features
Enable Issues/Discussions when ready; private vulnerability reporting; Dependabot alerts/security updates; secret scanning/push protection where available; dependency graph and CodeQL when source exists. Restrict Actions to approved, SHA-pinned actions. Squash merge and auto-delete head branches. Topics: rust, 3d-sculpting, 3d-modeling, wgpu, wasm, sdf, voxel, ai, mcp, cli, plugins. Add homepage only when demo verified.

## Environments
Create preview/staging/production; restrict deploy refs; scope secrets; require human production approval where plan supports. Add issue labels/milestones/project board.

## Required checks
Start docs-validation and required-gate. Add rust-quality, core-tests, coverage-core, security-audit, dependency/license and platform-smoke after phase 02. Stable checks must report deterministic outcomes.

## Maintenance
Weekly Dependabot triage; quarterly ruleset/token/environment audit; remove stale access; inspect Action artifacts/retention; recheck release claims before launch.

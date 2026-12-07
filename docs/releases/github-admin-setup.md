# GitHub Administration Checklist

This is an owner checklist. Repository file/branch operations do not automatically configure rulesets, repository security toggles or Actions environments. These settings are not claimed configured.

## Baseline observed 2026-12-07
- aliasfoxkde/SculptCraft is public; default branch main.
- Main branch-protection API returned protected=false when first inspected.
- The active repository ruleset is named Safeguards and targets main, stable/* and release/*.
- The current Safeguards configuration was found to require 22 status contexts plus CodeQL code-scanning, code-quality and 70% coverage rules. Those requirements were inherited before this repository had a Cargo workspace or matching analysis workflows and will block a docs-only PR.
- The planning branch now supplies a change-aware CI workflow with one stable required-gate status and conditional scope jobs. The latest run passed; docs and CI tooling ran, Rust was skipped because no Rust/workspace files changed.

## Safeguards ruleset: required owner update

Edit GitHub → SculptCraft → Settings → Rules → Rulesets → Safeguards.

1. Under required status checks, remove the 22 inherited contexts (Format, CodeQL, Clippy, Rustdoc, Build, WASM, platform tests, Aegis checks, Coverage, and the rest).
2. Add only required-gate, with GitHub Actions as the expected source. Do not require docs-validation, ci-tooling-validation or rust-quality individually; those jobs are intentionally conditional and may be skipped when their scope did not change.
3. Temporarily remove the CodeQL code-scanning requirement until a CodeQL workflow is configured to run on code changes and upload SARIF results.
4. Temporarily remove the Code Quality and 70% Code Coverage rules until the project has real source code, an established coverage baseline, and configured analysis/coverage uploads.
5. Keep the useful protections: pull-request review policy, no force-push, no deletion, linear history, and Copilot review if desired. Keep squash merge enabled.

Re-enable CodeQL, Code Quality and Coverage individually once their workflows and artifact/reporting paths exist. Do not make them globally mandatory before the repository can produce the required evidence. The per-PR CI gate is deliberately stable; its internal checks are dynamic.

## Main ruleset
Require PRs, the required-gate status check, conversation resolution, linear/squash policy, and block force pushes/deletion. Signed commits if signing is ready. Limit bypass to a documented emergency route. Require code-owner review for security/release paths when there are multiple maintainers.

During solo-maintainer phase, one mandatory approving review may block progress. Keep PR policy strict, but do not require a second approval if it prevents all progress. A draft PR waiting for review must not prevent agents from continuing independent implementation on a properly stacked branch.

## Repository/security features
Enable Issues/Discussions when ready; private vulnerability reporting; Dependabot alerts/security updates; secret scanning/push protection where available; dependency graph and CodeQL when source exists. Restrict Actions to approved, SHA-pinned actions. Squash merge and auto-delete head branches. Topics: rust, 3d-sculpting, 3d-modeling, wgpu, wasm, sdf, voxel, ai, mcp, cli, plugins. Add homepage only when demo verified.

## Environments
Create preview/staging/production; restrict deploy refs; scope secrets; require human approval for stable production promotion where supported. Add labels/milestones and a Projects board for leaf-task execution. Use parent SC IDs in issues and child task IDs for actual assignments.

## CI scope policy
- Docs/Markdown: validate required docs, local links and task dependency graph.
- CI automation: syntax-check helper scripts and run detector/selector regression tests.
- Rust source/workspace: run formatting, Clippy and tests for affected packages plus reverse dependants.
- Unknown scope or manual full run: conservative full validation.
- Merge queue: CI listens to merge_group.
- The stable required-gate job validates all applicable jobs; skipped unrelated jobs are expected, not failures.

Add WASM/native/mobile, security, coverage, fuzz, dependency/license and release jobs only as those build/test/deploy targets are implemented. Keep them conditional on their affected paths, with required-gate as the sole fixed branch-protection status.

## Maintenance
Weekly Dependabot triage; quarterly ruleset/token/environment audit; remove stale access; inspect Actions artifacts/retention; recheck release claims before launch.

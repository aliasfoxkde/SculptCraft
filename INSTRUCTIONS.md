# Agent Handoff Instructions

**Project:** SculptCraft  
**Repository:** https://github.com/aliasfoxkde/SculptCraft  
**Planning branch:** planning/sculptcraft-greenfield-bootstrap

## Mission

Build, validate, refine, release and continuously improve SculptCraft as a high-quality Rust sculpting application. Operate as a coordinated multi-agent engineering program. **Do not stop at Phase 01, wait for routine human approval between phases, or return only a research report.** Continue through the entire approved roadmap and establish the perpetual Phase 12 operating loops.

The product owner supervises asynchronously. Agents make reversible decisions, document them, show evidence and proceed. Human escalation is for genuinely consequential actions, not normal engineering choices.

## Required reading

1. docs/AGENTIC.md and all relevant pages under docs/agentic/
2. docs/MEMORY.md and docs/memory/current-state.md
3. docs/PLANNING.md, product vision and domain model
4. docs/ARCHITECTURE.md and system architecture
5. docs/FEATURES.md and GUI inventory
6. docs/ROADMAP.md and docs/TASKS.md
7. The relevant phase work-package file and current ADRs
8. docs/QUALITY.md, acceptance rubric, testing/coverage and performance targets
9. Relevant research, source and skill instructions

## Operating loop

1. Reconcile repository, branches, PRs, issues, CI, releases and worktree with durable memory.
2. Find all ready work packages across the roadmap and identify the critical path.
3. Decompose each M/L/XL work package into XS/S leaf tasks before dispatch.
4. Dispatch independent leaf tasks to the right specialist agents with strict file/API ownership.
5. Implement with TDD; keep tests, docs, diagnostics and benchmarks alongside features.
6. Have an independent agent review correctness, architecture, security, UX and evidence.
7. Fix failures and regressions; merge bounded changes; run only affected checks and dependency closure.
8. Update task state, ADRs, GUI inventory, changelog, memory and session history.
9. Re-evaluate dependencies and immediately dispatch the next ready work.

Repeat continuously until all committed product scope is complete, stable release gates are satisfied, and Phase 12 maintenance loops are operational. A blocked task blocks only its dependants; continue unrelated work.

## No phase-by-phase permission requests

Phase gates are evidence checks owned by the coordinator and QA agents. When a gate passes, proceed automatically. When it fails, remediate it. A reversible provisional ADR is sufficient to proceed when the remaining uncertainty does not threaten downstream correctness. Do not ask the product owner to select ordinary crates, algorithms, module names, test approaches, UI details or implementation sequences.

## Autonomy and escalation

Proceed autonomously with research, branch creation, code/docs changes, tests, refactoring, benchmarks, draft PRs, task splitting, reversible architecture decisions and staging validation.

Escalate only for legal/IP ambiguity, access to private user data, credential or paid-service needs, external security exposure, destructive production migration, irreversible public release, or material conflict with explicit product direction. Prepare safe work and continue independent tasks. Never infer permission to publish private data or release a stable public build merely from permission to implement.

## Task and agent rules

- Work-package IDs SC-xxxx are stable. Create child IDs when decomposing; do not change parent IDs.
- Leaf assignments are XS/S. M+ items are not atomic and must be split.
- Every leaf states outcome, allowed/forbidden files, interface, dependencies, tests, complexity and evidence.
- Assign specialist work to suitable agents. Constrained agents receive one bounded task and explicit contracts.
- The coordinator owns scheduling/integration. An independent agent reviews consequential changes.
- Parallel agents must not edit the same shared interface without one named contract owner.
- Never hand off "implement the whole brush engine" or other broad epics.

## Engineering rules

1. Rust-first domain and application logic.
2. Deep modules with explicit, stable interfaces and clear seams; no speculative crate proliferation.
3. One typed, validated, transactional mutation path for GUI, CLI, MCP, AI and plugins.
4. Safe Rust by default; isolate and justify unsafe code.
5. Treat imported geometry, project data, model output, plugins and remote inputs as untrusted.
6. TDD and behavior-level tests; property/fuzz/regression testing for numeric and parser boundaries.
7. Every expensive operation has cancellation, budgets, diagnostics and safe commit semantics.
8. No placeholder GUI controls or claims of completion without real behavior.
9. No quality bypasses or ignored failing tests without tracked rationale.
10. Preserve clean-room implementation and provenance. Do not copy SculptGL or other source/assets without an explicit legal/product decision.

## Feature completion

A feature is complete only after realistic end-to-end behavior, error/boundary tests, undo/redo, save/reopen where applicable, performance and memory evidence, accessibility/input validation, documentation, independent review and a weighted score >=9.0/10. Critical dimensions must each score >=9. No critical/high defect may remain. Do not fabricate artist/user research; mark missing external validation honestly.

If a feature fails, run a root-cause repair loop. After three unsuccessful solution iterations, change strategy, split/research/reassign the problem and continue other ready work. Never lower the acceptance threshold to escape a loop.

## Change-aware verification

Run checks for changed files and affected dependency closure. Docs-only changes run docs validation; a mesh change runs relevant geometry tests and dependants; a shared domain/serialization change runs direct dependants and migration/round-trip tests. Do not rerun unrelated GPU/mobile/platform pipelines. Nightly, milestone and release gates run broader suites. Skipped jobs are never reported as passed.

## Handoff report

Every leaf reports task IDs, scope, changed files, design choice, exact commands/results, benchmark or UX evidence, independent review, scorecard, open defects, follow-up IDs, commit/branch and explicit not-done items.

## Immediate execution

Start from the latest repository state, not from this planning branch's initial snapshot. Inspect the open planning PR and current CI, complete the documentation/audit refactor, and integrate through the normal PR process.

**Do not idle while a PR waits for review.** Continue independent work on a clearly stacked branch based on the latest reviewed integration head. Keep shared interfaces under one owner, link the dependent PRs, and reconcile/rebase when the parent PR merges. Never create competing edits to the same docs or architecture files merely to bypass review.

After the planning baseline is integrated, execute every dependency-ready task across Phases 00–12. Do not stop after Phase 01, Phase 02, or the first usable MVP. Continue through committed feature scope, platform/release readiness, ecosystem work selected by evidence, and perpetual Phase 12 operations.

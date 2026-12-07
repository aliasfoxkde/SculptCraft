# Agent Handoff Instructions

**Project:** SculptCraft  
**Starting point:** greenfield planning and repository bootstrap  
**Planning branch:** `planning/sculptcraft-greenfield-bootstrap`

This is the operational handoff. Read before changing the repository. Detailed design belongs under `docs/`; do not invent a competing plan.

## 1. Required reading order

1. `README.md`
2. `docs/MEMORY.md` and `docs/memory/current-state.md`
3. `docs/PLANNING.md` and `docs/planning/product-vision.md`
4. `docs/ARCHITECTURE.md` and `docs/planning/system-architecture.md`
5. `docs/FEATURES.md` and `docs/planning/gui-inventory.md`
6. `docs/ROADMAP.md`
7. `docs/TASKS.md` and the corresponding file in `docs/tasks/`
8. `docs/QUALITY.md`, `docs/quality/acceptance-rubric.md`, `docs/quality/testing-and-coverage.md`
9. `docs/RESEARCH.md` and the relevant research pages before changing a decision

## 2. Execution sequence — do not skip stages

**A — Plan and prove.** Resolve product boundaries, domain vocabulary, architecture seams, geometry representations, renderer/UI feasibility and licensing. Record decisions as ADRs. Run narrow prototypes and benchmarks where risk is material.

**B — Build the smallest complete skeleton.** Create a real Rust workspace, shared document model, typed command/transaction path, renderer boundary, minimal native viewport, browser/WASM path, CI, and a sample project that saves/reopens. Demonstrate input → typed mutation → render → save/reopen. Do not create empty placeholder modules for every future feature.

**C — Refine and expand.** Implement one end-to-end feature at a time. Use TDD, maintain the domain model, capture performance baselines, test failure modes, periodically audit architecture, and iterate on UX. A feature stays incomplete until it reaches at least 9.0/10 with evidence.

## 3. Task selection and agent suitability

- Select tasks from `docs/TASKS.md` and its phase files. Keep task IDs stable.
- Work only when dependencies are satisfied; record blockers instead of assuming.
- Complexity: **XS** <2 hours; **S** up to one focused day; **M** 1–3 days; **L** 3–5 days; **XL** epic. Split L/XL before assignment.
- Give isolated docs, fixture, manifest and settled-API test tasks to less capable agents. Reserve architecture, geometry kernels, concurrency, persistence, security and releases for specialists.
- Prefer independent tasks with disjoint file ownership. Do not let parallel agents change the same abstraction without an integration owner.
- One coordinating agent owns status, integration and final evidence.

## 4. Non-negotiable engineering rules

1. **Rust-first:** keep domain and application logic in Rust; JS/TS only as narrowly justified web/deploy glue.
2. **No premature architecture:** no abstraction, crate, service, feature flag, plugin API or dependency without a concrete consumer and test.
3. **Domain first:** use the glossary/model. Prefer precise domain types to vague universal `Object`, `Manager`, or `Service`.
4. **Deep modules:** prefer stable interfaces and cohesive internals over many shallow files.
5. **Deterministic commands:** all edits use typed domain commands and validated transactions. GUI, CLI, MCP, AI and plugins must not create separate mutation paths.
6. **Safe by default:** avoid unsafe Rust in domain crates. Isolate and justify necessary unsafe. Treat project files, meshes, plugins and model output as untrusted.
7. **TDD:** write a failing behavior test first, implement the smallest correct solution, refactor, prove.
8. **No fake completion:** a stub, mock, placeholder button, static screenshot or disabled control is not a feature. Controls must work and handle failure.
9. **No quality bypass:** do not lower lint, coverage, test, benchmark or rubric thresholds to get green CI. Exclusions require written reason and owner approval.
10. **No unverified reuse:** do not copy SculptGL or other source/assets into this clean-room implementation without an explicit license/IP decision.

## 5. Change and test policy

- Inspect branch, worktree, task state and relevant code before editing. Preserve unrelated work.
- Keep changes focused and commits atomic. Use Conventional Commits.
- Update docs, glossary, ADRs, task state and CHANGELOG for changes to public behavior, architecture, interfaces or project state.
- Run checks for changed files and affected dependency boundaries. Docs-only changes run docs checks; unrelated GPU/mobile suites do not need rerunning.
- Shared domain, serializer, geometry kernel or renderer interface changes trigger tests for direct dependents and relevant integrations.
- Run full workspace validation at milestone sign-off, release candidates and scheduled/nightly sweeps.
- Skipped is not passed; record exact reason.

## 6. Feature completion contract

A feature/GUI element is complete only when:
- Requirements are written and traceable to task/feature IDs.
- A realistic end-to-end workflow works, including cancel, undo/redo, save/reopen, errors and boundaries.
- Tests cover normal behavior, invalid input, limits, invariants and regressions.
- Performance is measured on reference scenes/hardware with no unexplained regression.
- UI states, shortcuts, focus, accessibility, keyboard/pen/touch and responsive behavior are validated.
- No critical/high-severity defect remains.
- Docs/help are correct.
- Weighted score is >=9.0/10 and every critical dimension is >=9, with evidence linked.

A score of 8.9 is not a pass. Do not round. An unsupported score is not evidence.

## 7. Agent handoff output

Every task handoff reports: task IDs and scope; files changed; design decisions and rejected alternatives; implementation summary; exact tests/checks and results; benchmark/UX evidence; rubric score or reason not ready; defects/risks/follow-up IDs; commit SHA/branch; and an explicit list of what was not done.

## 8. Skills and methods

Use skills as methods, not permission to execute arbitrary remote scripts. Inspect instructions, pin source commit, review commands/scripts/network/file access, and avoid broad credentials. Recommendations are mapped in `docs/research/agent-skills.md`: Matt Pocock codebase-design, improve-codebase-architecture, domain-modeling; Cursor pstack foundational thinking/model domain/TDD/prove it works; AStack baseline-audit/doc-structure/execution-first/repo-hygiene/CI/QA; StoryTold clean-room and pure-Rust workflows. Do not vendor third-party skill text without license review.

## 9. Immediate next actions

1. Review and merge the planning baseline after human review.
2. Complete GitHub settings checklist in `docs/releases/github-admin-setup.md`. Main was unprotected at baseline.
3. Execute phase 01 feasibility tasks.
4. Record evidence-based ADRs in `docs/knowledge/decision-log.md`.
5. Build phase 02 only after the architecture gate passes.

**Do not recreate the full ZBrush toolbar, generate hundreds of empty modules, or write a custom GPU geometry engine before proving its data model and performance envelope.**

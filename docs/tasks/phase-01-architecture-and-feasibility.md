# Phase 01 — Architecture and Feasibility

## Objective
Replace assumptions with prototypes, domain contracts, performance evidence and reviewed ADRs.

## Exit gate
Document/command model, UI/render stack, mesh/SDF candidates, persistence and automation boundaries are reviewed; no blocking risk remains.

## Atomic tasks

### SC-0101 — Run domain-modeling workshop
- **Complexity:** M
- **Dependencies:** SC-0004
- **Agent profile:** Domain architect
- **Deliverable:** Refine concepts, aggregate boundaries, invariants and lifecycle.
- **Acceptance:** Glossary/domain model includes concrete examples, invariants and open questions.
- **Status:** proposed

### SC-0102 — Specify benchmark artist workflows
- **Complexity:** M
- **Dependencies:** SC-0101
- **Agent profile:** Product/artist researcher
- **Deliverable:** Write blockout, mesh detail, SDF composition, export and tablet workflows.
- **Acceptance:** Each scenario has persona, setup, steps, expected outputs, failures and evaluation criteria.
- **Status:** proposed

### SC-0103 — Prototype Rust UI shell and viewport embedding
- **Complexity:** M
- **Dependencies:** SC-0101
- **Agent profile:** Rust UI specialist
- **Deliverable:** Compare egui/eframe with at least one viable alternative.
- **Acceptance:** Native+WASM demo; docking, viewport, input, stylus, accessibility and performance report.
- **Status:** proposed

### SC-0104 — Prototype wgpu renderer
- **Complexity:** M
- **Dependencies:** SC-0103
- **Agent profile:** Rendering specialist
- **Deliverable:** Render reference mesh, overlays, brush cursor and stress scene.
- **Acceptance:** Backend/feature matrix, frame metrics, device-loss behavior and memory report.
- **Status:** proposed

### SC-0105 — Compare mesh topology representations
- **Complexity:** M
- **Dependencies:** SC-0101
- **Agent profile:** Geometry specialist
- **Deliverable:** Prototype adjacency, spatial queries and one edit operation.
- **Acceptance:** Invariant tests, memory/runtime benchmarks, dependency and license review.
- **Status:** proposed

### SC-0106 — Prototype sparse SDF storage and CSG
- **Complexity:** M
- **Dependencies:** SC-0101
- **Agent profile:** Volume specialist
- **Deliverable:** Compare sparse bricks/adaptive fields and smooth Boolean composition.
- **Acceptance:** Preview and extraction prototype reports precision/error, cancellation, memory and CPU/GPU time.
- **Status:** proposed

### SC-0107 — Prototype project storage/recovery
- **Complexity:** M
- **Dependencies:** SC-0101
- **Agent profile:** Storage specialist
- **Deliverable:** Design versioned package and test atomic save/interruption/migration.
- **Acceptance:** Schema, bounded parser, checksums, recovery and malformed-input tests documented.
- **Status:** proposed

### SC-0108 — Define mesh/SDF conversion contract
- **Complexity:** M
- **Dependencies:** SC-0105, SC-0106
- **Agent profile:** Geometry architect
- **Deliverable:** Specify sign, scale, resolution, error and attribute-loss reporting.
- **Acceptance:** Round-trip fixtures and explicit fidelity contract; no silent loss.
- **Status:** proposed

### SC-0109 — Specify command/transaction/undo model
- **Complexity:** M
- **Dependencies:** SC-0101
- **Agent profile:** Application architect
- **Deliverable:** Prototype command schema, revisions, transactions and background jobs.
- **Acceptance:** Stale jobs rejected; adapters call one command surface; deterministic tests.
- **Status:** proposed

### SC-0110 — Evaluate MCP and plugin sandbox boundaries
- **Complexity:** M
- **Dependencies:** SC-0109
- **Agent profile:** Automation/security specialist
- **Deliverable:** Spike rmcp stdio and Wasmtime capability sandbox.
- **Acceptance:** Auth, quotas, cancellation, structured errors and hostile plugin behavior documented.
- **Status:** proposed

### SC-0111 — Review/accept architecture ADR package
- **Complexity:** S
- **Dependencies:** SC-0103, SC-0104, SC-0105, SC-0106, SC-0107, SC-0109, SC-0110
- **Agent profile:** Architecture owner
- **Deliverable:** Record evidence and accept/reject provisional stack decisions.
- **Acceptance:** ADRs have alternatives, evidence, tradeoffs, owner and revisit trigger; phase 02 inputs approved.
- **Status:** proposed

### SC-0112 — Publish benchmark scenes and test fixtures
- **Complexity:** S
- **Dependencies:** SC-0102, SC-0105, SC-0106
- **Agent profile:** QA/benchmark engineer
- **Deliverable:** Create generated/licensed test assets for workload sizes.
- **Acceptance:** Provenance is clear; tests cover small/medium/large/edge; metrics reproducible.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

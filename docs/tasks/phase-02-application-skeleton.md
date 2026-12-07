# Phase 02 — Application Skeleton

## Objective
Build the smallest complete native + browser app and prove the shared command path. Do not create empty modules for future features.

## Exit gate
Clean checkout builds. Native and browser targets create/open a sample, render geometry, apply a typed command, undo/redo and save/reopen. Minimal CLI and MCP smoke paths exercise the same command/query core. CI is green.

## Work packages

### SC-0201 — Create Cargo workspace and toolchain policy
- **Complexity:** S
- **Dependencies:** SC-0111
- **Agent profile:** Rust platform agent
- **Deliverable:** Add minimal workspace, MSRV, Cargo.lock, fmt/clippy and metadata.
- **Acceptance:** cargo build --locked works; only justified crates; license/release metadata present.
- **Status:** proposed

### SC-0202 — Implement minimal domain document
- **Complexity:** M
- **Dependencies:** SC-0201
- **Agent profile:** Rust domain agent
- **Deliverable:** Implement project/document/scene/object IDs, transforms and invariants.
- **Acceptance:** Behavior/property tests cover identity, transforms, invalid values and serialization contract.
- **Status:** proposed

### SC-0203 — Implement typed command transaction core
- **Complexity:** M
- **Dependencies:** SC-0202
- **Agent profile:** Rust application agent
- **Deliverable:** Add dispatch, validation, revisioning and undo/redo.
- **Acceptance:** Atomic commit; stale revision rejected; undo/redo exact and tested.
- **Status:** proposed

### SC-0204 — Implement minimal project save/load
- **Complexity:** M
- **Dependencies:** SC-0202
- **Agent profile:** Rust storage agent
- **Deliverable:** Persist scene with versioned manifest and atomic write.
- **Acceptance:** Round-trip and corruption/interrupted-save tests; format documented.
- **Status:** proposed

### SC-0205 — Integrate renderer snapshot contract
- **Complexity:** M
- **Dependencies:** SC-0111, SC-0202
- **Agent profile:** Rendering agent
- **Deliverable:** Display one scene object from immutable render snapshot.
- **Acceptance:** Resize/device-loss errors handled; renderer does not mutate domain data.
- **Status:** proposed

### SC-0206 — Build native application shell
- **Complexity:** M
- **Dependencies:** SC-0203, SC-0205
- **Agent profile:** Rust UI agent
- **Deliverable:** Window, viewport, menu, outliner, status and camera.
- **Acceptance:** P0 controls work; focus/keyboard and native smoke tests pass.
- **Status:** proposed

### SC-0207 — Build WebAssembly CSR entrypoint
- **Complexity:** M
- **Dependencies:** SC-0203, SC-0205
- **Agent profile:** WASM agent
- **Deliverable:** Compile shared core and render/open sample in browser.
- **Acceptance:** Browser does not require server app logic; import/export and memory failures tested.
- **Status:** proposed

### SC-0208 — Add sample project and vertical-slice tests
- **Complexity:** S
- **Dependencies:** SC-0204, SC-0206, SC-0207
- **Agent profile:** QA agent
- **Deliverable:** Create safe sample and automate edit/undo/save/reopen.
- **Acceptance:** Native/web scenarios pass; test report/screenshots attached.
- **Status:** proposed

### SC-0209 — Add change-aware Rust CI and coverage foundation
- **Complexity:** M
- **Dependencies:** SC-0201, SC-0203
- **Agent profile:** CI engineer
- **Deliverable:** Extend CI with workspace checks, affected-package selection and core coverage artifact.
- **Acceptance:** Stable check names; affected dependency closure selected; unrelated jobs skipped; no warning suppression.
- **Status:** proposed

### SC-0210 — Pass first vertical-slice rubric review
- **Complexity:** S
- **Dependencies:** SC-0208, SC-0209
- **Agent profile:** Independent QA/integration owner
- **Deliverable:** Reproduce workflow and score it; remediate deficiencies.
- **Acceptance:** Native/web both >=9/10; no critical/high defect; independent evidence attached.
- **Status:** proposed

### SC-0211 — Implement minimal CLI command smoke path
- **Complexity:** S
- **Dependencies:** SC-0203, SC-0204
- **Agent profile:** CLI/Rust agent
- **Deliverable:** Add one headless command to inspect a project and one command to execute a safe reversible document operation.
- **Acceptance:** CLI uses the shared command/query services; stable JSON output, exit codes, project-root scoping and contract tests pass.
- **Status:** proposed

### SC-0212 — Implement minimal MCP inspection smoke path
- **Complexity:** M
- **Dependencies:** SC-0203, SC-0204
- **Agent profile:** MCP/Rust agent
- **Deliverable:** Expose read-only project/object inspection over local stdio using the selected MCP SDK candidate.
- **Acceptance:** At least one real MCP client can list/call tools; malformed input, permissions, protocol errors and shutdown are tested. No remote HTTP listener is enabled by default.
- **Status:** proposed

## Execution notes
SC-0211 and SC-0212 run in parallel with the native/web vertical slice once command/storage contracts exist. Their completion is part of milestone M2, but mesh and SDF implementation can start from their own satisfied dependencies without waiting for every automation feature. Decompose M work packages into XS/S leaves before constrained-agent dispatch. Attach exact tests, benchmark metadata and evidence.

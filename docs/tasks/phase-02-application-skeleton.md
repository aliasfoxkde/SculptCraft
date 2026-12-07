# Phase 02 — Application Skeleton

## Objective
Build the smallest complete native + browser app; avoid empty modules for future features.

## Exit gate
Clean checkout builds; both targets open sample, render primitive, apply command, undo/redo and save/reopen; CI green.

## Atomic tasks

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
- **Deliverable:** Extend CI with workspace checks and core coverage artifact.
- **Acceptance:** Stable check names; affected jobs correct; no warning suppression.
- **Status:** proposed

### SC-0210 — Pass first vertical-slice rubric review
- **Complexity:** S
- **Dependencies:** SC-0208, SC-0209
- **Agent profile:** Integration owner
- **Deliverable:** Score workflow and remediate deficiencies.
- **Acceptance:** Native/web both >=9/10; no critical/high defect; evidence attached.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

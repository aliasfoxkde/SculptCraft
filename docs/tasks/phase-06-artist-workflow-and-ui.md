# Phase 06 — Artist Workflow and UI

## Objective
Make sculpting cohesive, discoverable, comfortable, accessible and responsive.

## Exit gate
P0/P1 GUI elements in scope reach >=9/10 in real workflows and tested inputs.

## Atomic tasks

### SC-0601 — Run artist usability study
- **Complexity:** M
- **Dependencies:** SC-0410, SC-0509
- **Agent profile:** UX researcher
- **Deliverable:** Observe novice and expert representative tasks.
- **Acceptance:** Issues ranked by impact/frequency; baseline recordings/tasks captured.
- **Status:** proposed

### SC-0602 — Implement non-destructive sculpt layers
- **Complexity:** M
- **Dependencies:** SC-0410
- **Agent profile:** Domain/UI pair
- **Deliverable:** Layer visibility/strength/reorder and composition.
- **Acceptance:** Behavior, undo and save/reopen tests.
- **Status:** proposed

### SC-0603 — Implement multiresolution workflow
- **Complexity:** M
- **Dependencies:** SC-0301, SC-0404
- **Agent profile:** Geometry specialist
- **Deliverable:** Linked mesh levels preserving detail.
- **Acceptance:** Transitions preserve source detail; memory stress test.
- **Status:** proposed

### SC-0604 — Implement dynamic topology/remesh UI
- **Complexity:** M
- **Dependencies:** SC-0301, SC-0404
- **Agent profile:** Geometry specialist
- **Deliverable:** Detail controls and controlled remesh.
- **Acceptance:** Attribute/mask preservation and topology quality tests.
- **Status:** proposed

### SC-0605 — Implement material/matcap workflow
- **Complexity:** M
- **Dependencies:** SC-0205
- **Agent profile:** Render/UI specialist
- **Deliverable:** Matcap, basic PBR material and paint feedback as scoped.
- **Acceptance:** Color-space and backend validation.
- **Status:** proposed

### SC-0606 — Polish workspace/docking/preferences
- **Complexity:** M
- **Dependencies:** SC-0601
- **Agent profile:** UI specialist
- **Deliverable:** Workspaces, responsive panels, shortcut search/preferences.
- **Acceptance:** Layout persistence, DPI, keyboard/focus and recovery tests.
- **Status:** proposed

### SC-0607 — Audit accessibility and tablet input
- **Complexity:** M
- **Dependencies:** SC-0601, SC-0606
- **Agent profile:** Access/input specialist
- **Deliverable:** Keyboard, labels, contrast, text scale, stylus/touch gestures.
- **Acceptance:** Critical findings remediated and matrix recorded.
- **Status:** proposed

### SC-0608 — Run GUI feature hill climb
- **Complexity:** M
- **Dependencies:** SC-0602, SC-0603, SC-0604, SC-0605, SC-0606, SC-0607
- **Agent profile:** UX/integration owner
- **Deliverable:** Score inventory elements and iterate on bottlenecks.
- **Acceptance:** Every signed-off P0/P1 item >=9/10 with evidence.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

# Phase 03 — Mesh and Viewport Foundation

## Objective
Establish reliable mesh data, navigation, selection and primitive/import workflows.

## Exit gate
Medium reference mesh can be inspected and transformed with valid topology, persistent edits and benchmark evidence.

## Atomic tasks

### SC-0301 — Implement mesh domain representation
- **Complexity:** M
- **Dependencies:** SC-0210
- **Agent profile:** Geometry specialist
- **Deliverable:** Implement chosen topology and attribute model behind stable interface.
- **Acceptance:** Index/connectivity/finite-value/attribute invariants property-tested.
- **Status:** proposed

### SC-0302 — Implement spatial query acceleration
- **Complexity:** M
- **Dependencies:** SC-0301
- **Agent profile:** Geometry specialist
- **Deliverable:** Add raycast, nearest surface and bounds query.
- **Acceptance:** Correct vs brute-force fixtures; refit and memory benchmark.
- **Status:** proposed

### SC-0303 — Implement camera/navigation model
- **Complexity:** S
- **Dependencies:** SC-0210
- **Agent profile:** UI interaction agent
- **Deliverable:** Orbit, pan, zoom, frame selection and projection state.
- **Acceptance:** Input maps, focus, bounded zoom and automated interactions tested.
- **Status:** proposed

### SC-0304 — Implement object and element picking
- **Complexity:** M
- **Dependencies:** SC-0302, SC-0303
- **Agent profile:** Render/geometry agent
- **Deliverable:** Add picking contract for scene selection.
- **Acceptance:** Stable under transforms, DPI, resize and occlusion.
- **Status:** proposed

### SC-0305 — Add primitives and transform tools
- **Complexity:** M
- **Dependencies:** SC-0301, SC-0303
- **Agent profile:** Application agent
- **Deliverable:** Primitive commands, transform gizmo and numeric entry.
- **Acceptance:** Undo/redo, world/local semantics and persistence tested.
- **Status:** proposed

### SC-0306 — Implement first mesh importer
- **Complexity:** M
- **Dependencies:** SC-0301
- **Agent profile:** Format specialist
- **Deliverable:** Select OBJ or glTF based on phase 01 decision.
- **Acceptance:** Malformed input bounded; axis/units/normals/attributes covered.
- **Status:** proposed

### SC-0307 — Implement viewport overlays/diagnostics
- **Complexity:** S
- **Dependencies:** SC-0304
- **Agent profile:** Rendering agent
- **Deliverable:** Grid, axes, wireframe, selection and statistics.
- **Acceptance:** Correct overlay, readability and no unexplained frame regression.
- **Status:** proposed

### SC-0308 — Benchmark supported mesh envelope
- **Complexity:** M
- **Dependencies:** SC-0301, SC-0302, SC-0307
- **Agent profile:** Performance engineer
- **Deliverable:** Measure reference scenes on named GPUs.
- **Acceptance:** p50/p95 interaction, memory and update data published.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

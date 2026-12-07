# Phase 07 — Interoperability and Production

## Objective
Make outputs dependable in downstream art, game, CAD and fabrication workflows.

## Exit gate
Representative assets export/import with documented limits, validation report and no silent data loss.

## Atomic tasks

### SC-0701 — Prioritize interchange formats
- **Complexity:** S
- **Dependencies:** SC-0111
- **Agent profile:** Pipeline architect
- **Deliverable:** Choose formats and map feature compatibility.
- **Acceptance:** Format/licensing/dependency matrix and fixtures reviewed.
- **Status:** proposed

### SC-0702 — Implement first mesh exporter
- **Complexity:** M
- **Dependencies:** SC-0301, SC-0701
- **Agent profile:** Format specialist
- **Deliverable:** Export chosen mesh format with transforms/normals/attributes.
- **Acceptance:** Round-trip fixtures pass; unsupported data reported.
- **Status:** proposed

### SC-0703 — Implement glTF/GLB interchange
- **Complexity:** M
- **Dependencies:** SC-0702
- **Agent profile:** Format specialist
- **Deliverable:** Support scoped scenes and materials.
- **Acceptance:** Independent application interoperability tests.
- **Status:** proposed

### SC-0704 — Implement STL/3MF fabrication export
- **Complexity:** M
- **Dependencies:** SC-0701
- **Agent profile:** Format specialist
- **Deliverable:** Support geometry, units and print validation.
- **Acceptance:** Scale/normals/watertightness test suite passes.
- **Status:** proposed

### SC-0705 — Implement asset validation report
- **Complexity:** M
- **Dependencies:** SC-0301, SC-0702
- **Agent profile:** Geometry/QA agent
- **Deliverable:** Report manifoldness, normals, bounds, scale and degenerates.
- **Acceptance:** Severity, fixes and batch consumption documented.
- **Status:** proposed

### SC-0706 — Prototype retopo and detail transfer
- **Complexity:** L
- **Dependencies:** SC-0410, SC-0705
- **Agent profile:** Geometry architect
- **Deliverable:** First split into child tasks; prototype guide/surface retopo and bake.
- **Acceptance:** No L task assigned as one implementation; feasibility report and child tasks created.
- **Status:** proposed

### SC-0707 — Build export presets and batch queue
- **Complexity:** M
- **Dependencies:** SC-0702, SC-0705
- **Agent profile:** Application agent
- **Deliverable:** Named profiles and cancellable batch export.
- **Acceptance:** Progress, partial failure and per-item reports tested.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

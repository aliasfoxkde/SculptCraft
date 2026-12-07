# Phase 04 — Sculpting Core

## Objective
Build expressive, pressure-aware brushes with reliable transaction/history and response.

## Exit gate
Artist completes representative mesh sculpt with core brushes, symmetry, masking, save/export and 9/10 scorecards.

## Atomic tasks

### SC-0401 — Define brush/stroke domain contract
- **Complexity:** M
- **Dependencies:** SC-0308
- **Agent profile:** Sculpt architect
- **Deliverable:** Define parameters, samples, falloff, spacing, pressure and operation semantics.
- **Acceptance:** Replay/determinism limits and validation are explicit.
- **Status:** proposed

### SC-0402 — Implement high-frequency input sampler
- **Complexity:** M
- **Dependencies:** SC-0401
- **Agent profile:** Input specialist
- **Deliverable:** Normalize mouse/stylus samples, pressure, tilt and timestamps.
- **Acceptance:** No sample reordering; bounded buffer; device tests.
- **Status:** proposed

### SC-0403 — Implement stroke transaction pipeline
- **Complexity:** M
- **Dependencies:** SC-0401, SC-0402
- **Agent profile:** Sculpt engineer
- **Deliverable:** Convert strokes to validated transaction/undo delta.
- **Acceptance:** Cancel/rollback, revisions and history tested.
- **Status:** proposed

### SC-0404 — Implement draw/inflate brush
- **Complexity:** M
- **Dependencies:** SC-0403, SC-0301
- **Agent profile:** Geometry specialist
- **Deliverable:** Surface displacement with falloff and pressure.
- **Acceptance:** Golden geometry/property tests; input-to-frame latency measured.
- **Status:** proposed

### SC-0405 — Implement smooth/flatten/move brushes
- **Complexity:** M
- **Dependencies:** SC-0404
- **Agent profile:** Geometry specialist
- **Deliverable:** Add core deformation/smoothing tools.
- **Acceptance:** Semantics documented; edge/perf tests pass.
- **Status:** proposed

### SC-0406 — Implement axial/radial symmetry
- **Complexity:** M
- **Dependencies:** SC-0403, SC-0404
- **Agent profile:** Sculpt engineer
- **Deliverable:** Mirror and radial stroke evaluation.
- **Acceptance:** Seam/transform tests; no unintended duplicate edits.
- **Status:** proposed

### SC-0407 — Implement masking and isolation
- **Complexity:** M
- **Dependencies:** SC-0403, SC-0301
- **Agent profile:** Sculpt engineer
- **Deliverable:** Mask storage, paint/erase/invert and hide/show selection.
- **Acceptance:** Mask persists, composes with brushes and round-trips.
- **Status:** proposed

### SC-0408 — Build brush shelf and settings UI
- **Complexity:** M
- **Dependencies:** SC-0404, SC-0405
- **Agent profile:** UI agent
- **Deliverable:** Implement controls/cursor/presets for core brushes.
- **Acceptance:** Inventory IDs map to functional controls; accessible keyboard behavior.
- **Status:** proposed

### SC-0409 — Implement brush preset serialization
- **Complexity:** S
- **Dependencies:** SC-0408
- **Agent profile:** Application agent
- **Deliverable:** Save/import versioned presets.
- **Acceptance:** Round-trip, migration and invalid preset tests.
- **Status:** proposed

### SC-0410 — Complete sculpt workflow acceptance
- **Complexity:** M
- **Dependencies:** SC-0405, SC-0406, SC-0407, SC-0408, SC-0409
- **Agent profile:** Artist QA/integration
- **Deliverable:** Run artist task study and benchmark hill climb.
- **Acceptance:** Critical rubric dimensions >=9; no critical/high defects.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

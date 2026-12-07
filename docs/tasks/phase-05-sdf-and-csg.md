# Phase 05 — SDF and CSG

## Objective
Add volume modeling as a first-class workflow, not a mesh-Boolean wrapper.

## Exit gate
Artist composes volumes, changes resolution, previews/cancels/commits and converts to mesh with measured fidelity.

## Atomic tasks

### SC-0501 — Implement volume field contract
- **Complexity:** M
- **Dependencies:** SC-0111
- **Agent profile:** Volume architect
- **Deliverable:** Define sign, bounds, transform, sampling and precision.
- **Acceptance:** Invariants explicit and invalid field rejected.
- **Status:** proposed

### SC-0502 — Implement sparse volume storage
- **Complexity:** M
- **Dependencies:** SC-0501
- **Agent profile:** Volume engineer
- **Deliverable:** Implement selected sparse/adaptive structure.
- **Acceptance:** Memory/query benchmark and checked allocation.
- **Status:** proposed

### SC-0503 — Implement primitive SDF evaluators
- **Complexity:** M
- **Dependencies:** SC-0502
- **Agent profile:** Geometry engineer
- **Deliverable:** Sphere, box, capsule, torus and approved primitives.
- **Acceptance:** Analytic references and gradients/bounds validated.
- **Status:** proposed

### SC-0504 — Implement Boolean and smooth composition
- **Complexity:** M
- **Dependencies:** SC-0503
- **Agent profile:** Geometry engineer
- **Deliverable:** Union, subtraction, intersection, smooth operations.
- **Acceptance:** Tolerance and subgroup tests; preview/commit contract.
- **Status:** proposed

### SC-0505 — Implement interactive volume preview
- **Complexity:** M
- **Dependencies:** SC-0504, SC-0205
- **Agent profile:** Rendering specialist
- **Deliverable:** Render fields through renderer contract.
- **Acceptance:** Quality tiers, progressive update, cancellation and CPU fallback.
- **Status:** proposed

### SC-0506 — Implement SDF-to-mesh extraction
- **Complexity:** M
- **Dependencies:** SC-0504
- **Agent profile:** Geometry specialist
- **Deliverable:** Extract surface at explicit resolution/error.
- **Acceptance:** Topology/normal tests and fidelity report.
- **Status:** proposed

### SC-0507 — Implement mesh-to-SDF conversion
- **Complexity:** M
- **Dependencies:** SC-0301, SC-0502
- **Agent profile:** Geometry specialist
- **Deliverable:** Convert supported meshes using robust inside/outside classification.
- **Acceptance:** Open/self-intersecting input policy, error and memory bounds tested.
- **Status:** proposed

### SC-0508 — Build SDF controls and volume layer UX
- **Complexity:** M
- **Dependencies:** SC-0504, SC-0505
- **Agent profile:** UI specialist
- **Deliverable:** Layer list, Boolean, blend, resolution and conversion warnings.
- **Acceptance:** Controls work and score >=9; resource estimates clear.
- **Status:** proposed

### SC-0509 — Validate hybrid mesh/SDF round-trip
- **Complexity:** M
- **Dependencies:** SC-0506, SC-0507
- **Agent profile:** QA/geometry agent
- **Deliverable:** Test mixed scenes, attributes and round-trips.
- **Acceptance:** No silent loss; error bounds and unsupported metadata reported.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

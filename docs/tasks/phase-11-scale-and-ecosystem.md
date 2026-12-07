# Phase 11 — Scale, Device Ecosystem and Advanced Workflows

## Objective

Expand beyond the initial sculpting workstation into a connected but local-first creative platform. This phase is a collection of independent work packages; agents may begin research/prototypes earlier when prerequisites exist. It is not a single sequential milestone.

## Work packages

### SC-1101 — Define device and peripheral integration model
- **Complexity:** M
- **Dependencies:** SC-0206, SC-0303
- **Agent profile:** Platform/input architect
- **Deliverable:** Stable device capability model for pen displays, tablets, 3D controllers, scanners, cameras, haptics and downstream fabrication devices.
- **Acceptance:** Device classes, discovery/permission model, hot-plug, capability negotiation, offline fallback and supported-platform matrix documented and prototyped.

### SC-1102 — Integrate advanced input peripherals
- **Complexity:** M
- **Dependencies:** SC-1101, SC-0607
- **Agent profile:** Input specialist
- **Deliverable:** Add prioritized pressure/tilt devices, 3D navigation controllers and optional haptic feedback through adapters.
- **Acceptance:** Calibration, reconnect, device loss, user mapping and input conformance tests pass.

### SC-1103 — Build scan and reference ingestion pipeline
- **Complexity:** M
- **Dependencies:** SC-0701, SC-0705, SC-1101
- **Agent profile:** Geometry/vision specialist
- **Deliverable:** Import point clouds, scanned meshes, reference images and supported camera/depth outputs.
- **Acceptance:** Source provenance, scale, alignment, memory limits and malformed-data handling validated.

### SC-1104 — Define secure edge-worker protocol
- **Complexity:** M
- **Dependencies:** SC-0801, SC-0805, SC-0809
- **Agent profile:** Distributed-systems/security specialist
- **Deliverable:** Versioned job envelopes for remote render, bake, remesh and analysis workers.
- **Acceptance:** Authenticated workers, signed job metadata, explicit data scopes, cancellation, resource budgets, revision checks and audit tested.

### SC-1105 — Implement capability-aware compute broker
- **Complexity:** M
- **Dependencies:** SC-1104, SC-0502, SC-0505
- **Agent profile:** Distributed compute specialist
- **Deliverable:** Discover eligible local/remote workers and schedule opt-in operations.
- **Acceptance:** Local-first fallback, hardware capability filtering, cost/latency visibility, stale-result rejection and reproducible job record.

### SC-1106 — Prototype local-first collaboration model
- **Complexity:** L
- **Dependencies:** SC-0203, SC-0204, SC-0809
- **Agent profile:** Distributed document architect
- **Deliverable:** Decompose into identity, event/revision model, conflict semantics, synchronization, offline recovery and UI child tasks before implementation.
- **Acceptance:** Prototype report compares approaches and documents conflict/data-loss guarantees; no monolithic collaboration implementation is assigned.

### SC-1107 — Build collaboration/synchronization vertical slice
- **Complexity:** L
- **Dependencies:** SC-1106
- **Agent profile:** Distributed systems team
- **Deliverable:** Implement only after SC-1106 produces reviewed child tasks and an accepted technical direction.
- **Acceptance:** Offline edits, reconnect, conflict visibility, permission revocation and data-integrity tests pass. Human-visible sharing/network actions remain opt-in.

### SC-1108 — Establish extension library operations
- **Complexity:** M
- **Dependencies:** SC-0907, SC-1007
- **Agent profile:** Ecosystem/security owner
- **Deliverable:** Operate signed extension discovery, review, reporting, removal and rollback.
- **Acceptance:** Publisher identity, provenance, license, permissions, vulnerability response and reproducible package checks are enforced.

### SC-1109 — Establish reusable asset library and provenance
- **Complexity:** M
- **Dependencies:** SC-0701, SC-0901
- **Agent profile:** Asset pipeline/product agent
- **Deliverable:** Versioned asset catalog for brushes, alphas, materials, presets, examples and models.
- **Acceptance:** License/provenance metadata, compatibility, safe import, attribution and export are verified.

### SC-1110 — Evaluate immersive and spatial workflows
- **Complexity:** M
- **Dependencies:** SC-0103, SC-0205, SC-1101
- **Agent profile:** Spatial UI specialist
- **Deliverable:** Prototype XR/VR viewing and sculpt interaction, or record evidence-based no-go.
- **Acceptance:** Comfort, input precision, latency, device support and workflow value compared to desktop/tablet.

### SC-1111 — Qualify additional mobile platforms
- **Complexity:** M
- **Dependencies:** SC-1006, SC-0207, SC-0607
- **Agent profile:** Mobile platform specialist
- **Deliverable:** Decide and test Android tablet/phone and iPad/iOS support expansion.
- **Acceptance:** Actual hardware tests for lifecycle, memory, file access, stylus, GPU and release policy; unsupported targets are explicitly documented.

### SC-1112 — Evaluate advanced DCC scope
- **Complexity:** S
- **Dependencies:** SC-0410, SC-0705
- **Agent profile:** Product/research analyst
- **Deliverable:** Business/user evidence and architecture assessment for UV editing, baking expansion, rigging, animation, simulation or full rendering.
- **Acceptance:** Each candidate gets a separate problem statement, cost, differentiation, interop alternative and build/buy/defer recommendation. No scope creep by default.

## Operating notes

These work packages do not need to wait as a group. Hardware/input, asset library, edge compute, collaboration and immersive work can be explored independently when their prerequisites exist. Decompose L work into leaf tasks before dispatch. Continue Phase 12 operational improvement regardless of whether every optional Phase 11 capability is selected.

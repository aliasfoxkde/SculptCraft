# Phase 08 — Agent Platform

## Objective
Expand the early Phase 02 CLI/MCP smoke paths into complete, safe, headless automation and AI workflows. Do not create a second mutation path or require human approval for every harmless reversible operation.

## Exit gate
GUI, CLI and MCP use the same typed operations. Capability policy, risk-tiered preview/approval, audit, stale-state rejection and rollback are enforced. AI output cannot execute arbitrary text.

## Work packages

### SC-0801 — Define extended CLI and JSON contract
- **Complexity:** M
- **Dependencies:** SC-0211, SC-0705
- **Agent profile:** CLI architect
- **Deliverable:** Expand initial CLI into project, scene, geometry, import/export, validation, batch and render command groups.
- **Acceptance:** Stable schemas/exit codes, versioning policy, contract tests and documented compatibility.
- **Status:** proposed

### SC-0802 — Implement CLI inspection and validation
- **Complexity:** M
- **Dependencies:** SC-0801
- **Agent profile:** CLI engineer
- **Deliverable:** Project info, object listing, mesh/volume diagnostics and validation reports.
- **Acceptance:** Golden JSON, machine-readable errors, resource limits and root-sandbox tests.
- **Status:** proposed

### SC-0803 — Implement CLI import/export/batch
- **Complexity:** M
- **Dependencies:** SC-0802, SC-0702
- **Agent profile:** CLI engineer
- **Deliverable:** Expose format conversion and cancellable batch operations.
- **Acceptance:** Same domain path as GUI; cancellation/progress/partial failure tests.
- **Status:** proposed

### SC-0804 — Define expanded MCP tools/resources/prompts
- **Complexity:** M
- **Dependencies:** SC-0212, SC-0705
- **Agent profile:** MCP architect
- **Deliverable:** Expand the initial read-only MCP contract to geometry inspection, approved mutations, export and preview resources.
- **Acceptance:** Schemas, protocol compatibility, capability matrix and error contract reviewed.
- **Status:** proposed

### SC-0805 — Implement local stdio MCP server
- **Complexity:** M
- **Dependencies:** SC-0804
- **Agent profile:** MCP engineer
- **Deliverable:** Implement inspection and scoped mutation tools over local stdio.
- **Acceptance:** Client compatibility, malformed call, timeout, permission, cancellation and stale-revision tests.
- **Status:** proposed

### SC-0806 — Implement risk-tiered preview and approval policy
- **Complexity:** M
- **Dependencies:** SC-0805
- **Agent profile:** Security/UX pair
- **Deliverable:** Show affected objects, operations, cost and warnings; permit configured low-risk reversible actions under explicit session capabilities; require confirmation for destructive, expensive or external actions.
- **Acceptance:** Default-deny for ungranted capabilities; no protected command bypass; deny/cancel/stale-state and approval audit tests.
- **Status:** proposed

### SC-0807 — Implement AI provider abstraction
- **Complexity:** M
- **Dependencies:** SC-0203, SC-0801
- **Agent profile:** AI/platform agent
- **Deliverable:** BYO/local provider contract, model capabilities, privacy and budget metadata.
- **Acceptance:** Rate-limit, provider-failure, budget, secret-handling and offline fallback tests.
- **Status:** proposed

### SC-0808 — Build AI proposal and inspection workflow
- **Complexity:** M
- **Dependencies:** SC-0806, SC-0807
- **Agent profile:** AI product agent
- **Deliverable:** Convert model output into validated typed proposals and previews.
- **Acceptance:** No free-form model text execution; provenance, undo and rejection paths work.
- **Status:** proposed

### SC-0809 — Implement audit and agent revocation
- **Complexity:** M
- **Dependencies:** SC-0805, SC-0806
- **Agent profile:** Security engineer
- **Deliverable:** Record actor/capability/request/result and revoke automation sessions.
- **Acceptance:** Redaction, retention, revocation, idempotency and replay tests pass.

## Execution notes
CLI/MCP contract and client smoke work begins in Phase 02. Phase 08 is expansion, not the first introduction of agent integration. Low-risk local mutations may run under a previously granted scoped capability; explicit confirmation is reserved for higher-risk operations. Decompose M work packages before assigning to constrained agents.

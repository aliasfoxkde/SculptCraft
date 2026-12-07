# Phase 08 — Agent Platform

## Objective
Expose safe headless/project operations without a second mutation path.

## Exit gate
GUI, CLI and MCP use same commands; permission, preview, confirm, audit and rollback are enforced.

## Atomic tasks

### SC-0801 — Define CLI and JSON contract
- **Complexity:** M
- **Dependencies:** SC-0203, SC-0705
- **Agent profile:** CLI architect
- **Deliverable:** Command groups, output/error schemas and exit codes.
- **Acceptance:** Stable schemas and contract tests.
- **Status:** proposed

### SC-0802 — Implement CLI inspection/validation
- **Complexity:** M
- **Dependencies:** SC-0801
- **Agent profile:** CLI engineer
- **Deliverable:** Project info, object listing and validation.
- **Acceptance:** Golden JSON, error codes and root-sandbox tests.
- **Status:** proposed

### SC-0803 — Implement CLI import/export/batch
- **Complexity:** M
- **Dependencies:** SC-0802, SC-0702
- **Agent profile:** CLI engineer
- **Deliverable:** Expose format and batch operations.
- **Acceptance:** Uses same domain path; cancel/progress/error tests.
- **Status:** proposed

### SC-0804 — Define MCP tools/resources/prompts
- **Complexity:** M
- **Dependencies:** SC-0801
- **Agent profile:** MCP architect
- **Deliverable:** Read/write tool schema and capability policy.
- **Acceptance:** Protocol and permission matrix reviewed.
- **Status:** proposed

### SC-0805 — Implement local stdio MCP server
- **Complexity:** M
- **Dependencies:** SC-0804
- **Agent profile:** MCP engineer
- **Deliverable:** Expose inspection and approved mutation path.
- **Acceptance:** Client compatibility, malformed call, timeout and permission tests.
- **Status:** proposed

### SC-0806 — Implement preview and human approval
- **Complexity:** M
- **Dependencies:** SC-0805
- **Agent profile:** Security/UX pair
- **Deliverable:** Show target objects, operations, cost and warnings before edit.
- **Acceptance:** No protected command bypass; deny/cancel/stale-state tested.
- **Status:** proposed

### SC-0807 — Implement AI provider abstraction
- **Complexity:** M
- **Dependencies:** SC-0801
- **Agent profile:** AI/platform agent
- **Deliverable:** BYO/local provider contract, capabilities and privacy metadata.
- **Acceptance:** Rate-limit, provider-failure, budget and secret-handling tests.
- **Status:** proposed

### SC-0808 — Build AI proposal and inspection workflow
- **Complexity:** M
- **Dependencies:** SC-0806, SC-0807
- **Agent profile:** AI product agent
- **Deliverable:** Convert model output to validated typed proposal and preview.
- **Acceptance:** No free-form model text execution; operation provenance and undo.
- **Status:** proposed

### SC-0809 — Implement audit and agent revocation
- **Complexity:** M
- **Dependencies:** SC-0805, SC-0806
- **Agent profile:** Security engineer
- **Deliverable:** Record actor/capability/request/result and revoke sessions.
- **Acceptance:** Redaction, retention and revoked-client tests.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

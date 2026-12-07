# Phase 09 — SDK and Extensions

## Objective
Create a stable, permissioned extension contract and maintainable discovery path.

## Exit gate
Sample plugin builds, installs, runs within quotas, calls host-mediated commands, can be revoked and removed.

## Atomic tasks

### SC-0901 — Define versioned public SDK contract
- **Complexity:** M
- **Dependencies:** SC-0805
- **Agent profile:** SDK architect
- **Deliverable:** Select stable commands/queries and compatibility rules.
- **Acceptance:** No stable Rust ABI promise; contract and deprecation tests.
- **Status:** proposed

### SC-0902 — Define plugin manifest/capabilities
- **Complexity:** M
- **Dependencies:** SC-0901
- **Agent profile:** Security/SDK agent
- **Deliverable:** ID/version/API/publisher/license/hash/grant manifest.
- **Acceptance:** Default-deny and schema compatibility tests.
- **Status:** proposed

### SC-0903 — Prototype Wasmtime component host
- **Complexity:** M
- **Dependencies:** SC-0902
- **Agent profile:** WASM security specialist
- **Deliverable:** Load component with fuel/memory/time limits.
- **Acceptance:** Reject invalid imports, quota exhaustion and unauthorized calls.
- **Status:** proposed

### SC-0904 — Implement host-mediated document API
- **Complexity:** M
- **Dependencies:** SC-0901, SC-0903
- **Agent profile:** SDK engineer
- **Deliverable:** Expose typed commands/queries without raw mutable document refs.
- **Acceptance:** Plugin cannot bypass transactions/undo; permission tests.
- **Status:** proposed

### SC-0905 — Build plugin manager UX
- **Complexity:** M
- **Dependencies:** SC-0902, SC-0904
- **Agent profile:** UI/security pair
- **Deliverable:** Install/verify/enable/disable/update/revoke/remove.
- **Acceptance:** Publisher/license/grant visible; no silent execution.
- **Status:** proposed

### SC-0906 — Create example plugin/conformance harness
- **Complexity:** M
- **Dependencies:** SC-0904
- **Agent profile:** SDK QA
- **Deliverable:** Build sample and adversarial conformance tests.
- **Acceptance:** Docs and compatibility/security tests pass.
- **Status:** proposed

### SC-0907 — Define extension library governance
- **Complexity:** S
- **Dependencies:** SC-0905, SC-0906
- **Agent profile:** Product/security owner
- **Deliverable:** Signing, moderation, reports, rollback and discovery policy.
- **Acceptance:** Marketplace is not launched until operations and incident process approved.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

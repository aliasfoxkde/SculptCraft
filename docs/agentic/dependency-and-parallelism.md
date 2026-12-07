# Dependency Graph and Parallel Workstreams

## Critical path

The minimal foundation is:
`domain vocabulary → UI/renderer and document/command/storage prototypes → evidence-backed ADRs → Rust vertical slice → stable mesh/document editing → core sculpt strokes → integrated artist workflow → production validation → release hardening`.

Phase numbers communicate maturity, not a rule that every activity must run serially.

## Parallel lanes

After the shared document, command and renderer contracts are stable, schedule these lanes concurrently when dependencies permit:

1. **Mesh sculpting:** mesh topology, picking, brush/stroke system, symmetry, masks, multires.
2. **Volume modeling:** sparse SDF storage, primitives, CSG, preview and conversion. It can prototype in Phase 01 and implement after the shared document/renderer boundaries exist; it does not need to wait for the mesh brush suite.
3. **Interoperability:** format research and fixture curation can begin early; individual import/export operations follow representation APIs.
4. **Automation:** CLI and MCP contract smoke tests should begin with the shared command service in Phase 02. Phase 08 expands them into comprehensive headless/agent workflows; automation must not be postponed until all sculpting features finish.
5. **Quality/security:** parser fuzzing, resource budgets, CI, observability and supply-chain controls start with the first real implementation and grow with each trust boundary.
6. **Platform:** native and browser builds are proven in the skeleton; OS packaging, signing and mobile qualification mature in parallel with feature development.
7. **UX/documentation:** task-based research, interaction specs and docs evolve alongside each capability, rather than waiting until a late polish phase.

## Dependency discipline

- Depend on a public contract, not another task's whole phase.
- Use reviewed interface contracts/fixtures to unblock independent implementation.
- Keep mesh/SDF conversion dependent on both representations, but do not make SDF primitive/Boolean prototypes depend on mesh sculpting.
- Keep CLI/MCP adapter smoke paths dependent on the command core, not on the final export suite.
- Release hardening can begin as soon as a target produces an artifact; final signing/promotion waits for the release candidate gates.
- When a dependency changes, update the affected graph and notify all owners before integration.

## Phase gates are local

A phase gate verifies that its deliverable is safe to build upon. It is not a human presentation checkpoint. A failed gate blocks dependent tasks but leaves independent tasks available. An ADR can be provisional if reversible and evidence-backed. If a decision is critical to a dependent feature, the orchestrator creates a bounded spike; it does not wait indefinitely for owner input.

## Critical-path and queue management

At each reconciliation, identify the current critical path, parallel ready lanes, blocked leaves and risk-reduction tasks. Prioritize unblocking work with high downstream leverage. Do not allow low-impact polish or speculative future scope to starve P0 product behavior.

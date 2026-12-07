# Project Memory

Compact reference for the autonomous engineering coordinator and future sessions.

## Current state
Greenfield SculptCraft planning/bootstrap PR is open. Its first docs workflow passed. No Cargo workspace or application implementation exists yet. The current audit refactor adds the agentic control plane, Phase 11/12 work packages and change-aware CI; verify latest commit/Actions before relying on the snapshot.

## Non-negotiable invariants
- Rust-first domain/application logic; strict clean-room provenance.
- Mesh and SDF are first-class.
- GUI, CLI, MCP, AI and plugins use one typed command/query path.
- Local/offline authoring, opt-in networking and human-governed external effects.
- Continuous multi-agent execution; never stop after Phase 01 or request routine phase approval.
- Phase gates block only dependants; other ready work continues.
- M+ work packages are decomposed to XS/S leaves before constrained-agent dispatch.
- Independent QA; >=99% testable-core coverage target; feature acceptance >=9/10.
- Change-aware CI; no unrelated test/deploy reruns.
- Phase 12 is perpetual and must not be marked complete.

## Next operating action
Reconcile the latest PR/branch/Actions state, complete the documentation/audit refactor, integrate through normal PR process, then continuously execute all dependency-ready work across Phases 00–12. See [agentic execution](AGENTIC.md), [current state](memory/current-state.md), [decision log](knowledge/decision-log.md) and [sessions](SESSIONS.md).

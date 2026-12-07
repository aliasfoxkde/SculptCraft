# Project Memory

Compact reference for the autonomous engineering coordinator and future sessions.

## Current state
Greenfield SculptCraft planning/bootstrap PR #1 is open and draft. The latest agentic refactor and change-aware CI are committed; latest observed CI run #6 and PR run #7 passed. No Cargo workspace or application implementation exists.

## Invariants
- Rust-first domain/application logic; strict clean-room provenance.
- Mesh and SDF are first-class.
- GUI, CLI, MCP, AI and plugins use one typed command/query path.
- Local/offline authoring; opt-in networking and human-governed external effects.
- Continuous multi-agent execution; never stop after Phase 01/02 or request routine phase approval.
- Phase gates block only dependants; all other ready work continues.
- M+ work packages decompose into XS/S leaves before constrained-agent dispatch.
- Independent QA; >=99% testable-core coverage target; features >=9/10.
- Change-aware CI; no unrelated checks for untouched scopes.
- Phase 12 is perpetual and must not be marked complete.

## Next
Review/integrate PR #1 through normal process, then execute all dependency-ready tasks across Phases 00–12. See [agentic execution](AGENTIC.md), [current state](memory/current-state.md), [decisions](knowledge/decision-log.md), [sessions](SESSIONS.md).

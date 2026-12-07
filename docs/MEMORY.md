# Project Memory

Compact reference for future sessions and agents.

## Current state
SculptCraft is greenfield. Initial main contained Apache-2.0 LICENSE and minimal README. The planning branch adds documentation, handoff, GitHub templates, Dependabot and docs CI. No Cargo workspace/app source exists.

## Invariants
- Rust-first domain/application core.
- Strict clean-room default; source/assets not copied without explicit IP/license decision.
- Mesh and SDF are first-class, with explicit conversions.
- One typed command path for GUI/CLI/MCP/AI/SDK/plugins.
- AI operations human-governed, previewable, validated, undoable.
- Offline-first local authoring.
- 99% coverage target for testable first-party core.
- Every user-facing feature >=9/10 before sign-off.
- Plan → skeleton → vertical slices → refine.

## Next
Review/merge branch; configure GitHub rules/security/environments; execute phase 01; accept ADRs; build phase 02 vertical slice. See [current state](memory/current-state.md), [decisions](knowledge/decision-log.md), [sessions](SESSIONS.md).

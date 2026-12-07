# Agent Skills and Engineering Methods

These upstream skills were inspected by directory/file on 2026-12-07. They are external methods, not project policy. Pin upstream commit SHAs when adopting executable skill packages. Never run remote scripts blindly or expose secrets.

## Matt Pocock — engineering
Repository: https://github.com/mattpocock/skills/tree/main/skills/engineering/
- [codebase-design](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) — deep modules, interfaces, seams, adapters, depth, leverage and locality. Use before module design/refactor.
- [improve-codebase-architecture](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) — scan recent codebase friction, produce a visual report of deepening candidates and choose the highest-value refactor. Adapt its user-pick step: coordinator/reviewer selects a reversible evidence-backed candidate and proceeds; do not block the user on routine refactors.
- [domain-modeling](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) — challenge terms, edge cases and domain relationships; update glossary inline and record material trade-offs as ADRs.
- Also relevant: [tdd](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd), [to-tickets](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets), [implement-spec](https://github.com/mattpocock/skills/tree/main/skills/engineering/implement-spec), [diagnosing-bugs](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs), and [code-review](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review).

## Cursor pstack
Directory inspected: https://github.com/cursor/plugins/tree/main/pstack/skills/
Important exact skill names:
- swarm — frame/fan-out/aggregate/report parallel work with explicit done predicate, standalone briefs and evidence.
- principle-never-block-on-the-human — proceed on reversible work; escalate irreversible external actions.
- principle-outcome-oriented-execution — optimize for delivered outcomes, not activity.
- principle-sequence-verifiable-units — split work into verifiable units.
- principle-prove-it-works and principle-test-behavior-not-implementation.
- principle-foundational-thinking, principle-exhaust-the-design-space, principle-boundary-discipline, principle-model-the-domain, principle-fix-root-causes, principle-make-operations-idempotent and principle-encode-lessons-in-structure.
- architect, benchmark-checklist, blast-radius, correct, figure-it-out, interrogate, statechart, tdd, reflect and show-me-your-work are additional candidates.

Apply swarm as Frame → Fan out → Aggregate → Report. Worker dropout or missing evidence is a gap, never a pass.

## AStack
Directory inspected: https://github.com/aliasfoxkde/AStack/tree/main/skills/
Verified directories: baseline-audit, context-routing, doc-structure, execution-first, github-actions, github-releases, github-repository, memory-curation, pattern-scan, qa, remote-ci and repo-hygiene.

## StoryTold references
- https://github.com/storytold/craft-anything — clean-room behavior research and agent build/verify/refine process.
- https://github.com/storytold/texturecraft — adjacent Rust 3D app, native/web, CLI/MCP.
- https://github.com/storytold/craft-libs — shared Rust workspace patterns.
- https://github.com/storytold/artcraft/issues/2160 — open SculptCraft proposal, not delivered application.

## Safe adoption
Inspect exact skill instructions and commit; record URL/SHA/date/environment; review scripts/network/file access/credentials; pin versions; never vendor prompt text without license review. Adapt interactive user-selection steps to independent agent review for reversible work, preserving escalation for consequential decisions.

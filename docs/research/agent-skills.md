# Agent Skills and Methods

Use skills as methods, not permission to run arbitrary remote scripts. Local instructions remain authoritative.

## Matt Pocock
- [codebase-design](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design): deep modules, interfaces, seams, leverage and locality.
- [improve-codebase-architecture](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture): recurring friction scan and HTML architecture report; use before major features/after substantial code, not on an empty repo or every trivial edit.
- [domain-modeling](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling): ubiquitous language, domain boundaries, edge cases, glossary and ADRs.

## Cursor pstack
https://github.com/cursor/plugins/tree/main/pstack/skills/ — foundational thinking, exhaust design space, model domain, boundary discipline, sequence verifiable units, prove it works, TDD, fix root causes, minimize reader load and encode lessons in structure.

## AStack
https://github.com/aliasfoxkde/AStack/tree/main/skills/ — baseline-audit, context-routing, doc-structure, execution-first, github-actions, github-releases, github-repository, memory-curation, pattern-scan, qa, remote-ci, repo-hygiene.

## StoryTold
- https://github.com/storytold/craft-anything — clean-room behavior research and agent build/verify/refine.
- https://github.com/storytold/texturecraft — adjacent Rust 3D app, native/web, CLI/MCP patterns.
- https://github.com/storytold/craft-libs — shared Rust workspace and release patterns.
- https://github.com/storytold/artcraft/issues/2160 — open SculptCraft app proposal, not a completed implementation.

## Adoption protocol
Inspect upstream skill and exact commit; record URL/SHA/date/environment; review scripts/network/file access/credentials; pin version; do not expose secrets/private assets; do not vendor skill text without license review; report files and verification. Cadence: domain/codebase design pre-architecture; architecture review pre-major build; TDD/QA during work; audit/pattern scan/repo hygiene at phase close.

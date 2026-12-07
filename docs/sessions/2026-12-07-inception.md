# Session: Project Inception and Greenfield Plan

**Date:** 2026-12-07  
**Scope:** Product/research, architecture direction, docs/repo bootstrap and multi-agent handoff.  
**Branch:** planning/sculptcraft-greenfield-bootstrap

## Starting condition
Repository contained minimal README and Apache License 2.0. No app source, Cargo workspace, docs structure, templates, CI, backlog or release plan. Baseline main SHA: ed3c7c8f53d45a0254c29e00256637133af2073b. Main was only branch and unprotected.

## User intent
Experimental open-source clean-room sculpting app in pure Rust; SculptGL as basic reference and StoryTold as engineering inspiration; future AI, CLI, MCP, SDK, plugins/library, native desktop, WebAssembly and possible Android. Quality/adoption/scale/agent handoff are central.

## Findings
- Upstream SculptGL archived January 2026, MIT-licensed: behavior reference only, not Rust architecture.
- MagicaCSG likely is the realtime merging tool recalled: nondestructive SDF and CSG, not polygon welding.
- Sculptura 2 is a compelling SDF/volume workflow reference.
- Nomad demonstrates mobile polygon sculpting, layers, multires/remesh and Dyntopo.
- Blender is open-source sculpting/interchange reference; avoid inheriting full DCC scope.
- Autodesk discontinued Mudbox on 2026-11-07; historical workflow reference.
- Adobe Dimension is adjacent staging, Substance Modeler closer to clay/VR modeling.
- TopoGun is retopo specialist; MeshMolder and Putty3D are simpler sculpting/mobile references.
- StoryTold ArtCraft issue #2160 is an open SculptCraft proposal, not an app implementation. TextureCraft/Craft Libraries are adjacent Rust/automation references.

## Proposed architecture
Rust-first domain/application; mesh and SDF first-class; one typed command/transaction layer shared by GUI/CLI/MCP/AI/plugins; wgpu and egui/eframe candidates; versioned local project format; rmcp MCP; WASM plugin sandbox; CSR-first Web. Native desktop priority; Android feasibility gate.

## Quality/governance
Plan → minimal skeleton → end-to-end feature refinement. TDD, strict lint/audit, 99% coverage target for testable core, GUI inventory and 9/10 feature rubric. Run checks for touched files/dependency boundaries; full sweeps at milestones/releases.

## Prepared in branch
README/INSTRUCTIONS/CHANGELOG; docs category hierarchy; product/domain/architecture/research/tasks/features/quality/releases/security/memory/session; phase backlog; GUI inventory; GitHub policies/templates/CODEOWNERS/Dependabot/docs CI. Existing LICENSE preserved.

## Open choices
UI framework, mesh topology, sparse volume design, project serializer/history, MVP brush set/benchmarks, format priority, plugin API/marketplace, AI runtime/provider, Android/iOS. Resolve through phase 01 prototypes and ADRs.

## Handoff
Review branch/links/workflow; merge after human review; complete GitHub admin checklist; start phase 01; record evidence-based ADRs; build phase 02 vertical slice. No app implementation was made in this session.

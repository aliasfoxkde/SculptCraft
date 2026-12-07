# Features

This capability roadmap is supported by a canonical [GUI inventory](planning/gui-inventory.md). IDs are stable. A control is implemented only when it works, has tests and platform/input validation, docs and a 9/10 scorecard.

| Capability | Scope | Detail |
|---|---|---|
| App shell | Menus, panels, workspaces, shortcuts, accessibility | [GUI inventory](planning/gui-inventory.md) |
| Document/scene | Projects, objects, transforms, history, autosave | [Domain model](planning/domain-model.md) |
| Viewport | Camera, selection, projection, overlays and clipping | [GUI inventory](planning/gui-inventory.md) |
| Sculpting | Brush engine, pressure, strokes, symmetry, masks | [Phase 04](tasks/phase-04-sculpting-core.md) |
| Mesh/topology | Primitives, subdivision, remesh, Dyntopo, retopo | [Phase 03](tasks/phase-03-mesh-and-viewport.md) |
| SDF/CSG | Volume layers, primitives, Boolean composition, blend, conversion | [Phase 05](tasks/phase-05-sdf-and-csg.md) |
| Layers/modifiers | Editable sculpt/paint layers, masks, history | [Domain model](planning/domain-model.md) |
| Materials/render | Matcap, PBR preview, lighting and paint feedback | [Phase 06](tasks/phase-06-artist-workflow-and-ui.md) |
| Interchange | OBJ, STL, PLY, glTF/GLB, 3MF; USD later | [Phase 07](tasks/phase-07-interoperability-and-production.md) |
| AI/agents | Safe proposals, inspection, generation, provenance | [AI architecture](planning/ai-cli-mcp-sdk.md) |
| CLI/MCP | Headless automation and structured tool protocol | [AI architecture](planning/ai-cli-mcp-sdk.md) |
| SDK/plugins | Versioned contract, WASM sandbox, discovery/signing | [Phase 09](tasks/phase-09-sdk-and-extensions.md) |
| Delivery | Native packages, web demo, Android feasibility | [Releases](RELEASES.md) |

The first release is a coherent sculpting vertical slice, not every item listed. Deferred capabilities stay visible with status/rationale.

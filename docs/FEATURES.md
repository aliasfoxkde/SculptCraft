# Features

The [GUI inventory](planning/gui-inventory.md) is the canonical register of visible controls. Each feature maps to work packages, test scenarios and a 9/10 acceptance scorecard. IDs remain stable.

| Capability | Scope | Detail |
|---|---|---|
| App shell | Menus, panels, workspace, shortcuts, accessibility | [GUI inventory](planning/gui-inventory.md) |
| Document/scene | Projects, objects, transforms, history, recovery | [Domain model](planning/domain-model.md) |
| Viewport | Camera, selection, projection, overlays, clipping | [GUI inventory](planning/gui-inventory.md) |
| Sculpting | Brush/stroke engine, pressure, symmetry, masks | [Phase 04](tasks/phase-04-sculpting-core.md) |
| Mesh/topology | Primitives, subdivision, remesh, Dyntopo, retopo | [Phase 03](tasks/phase-03-mesh-and-viewport.md) |
| SDF/CSG | Volume layers, fields, Boolean composition, conversion | [Phase 05](tasks/phase-05-sdf-and-csg.md) |
| Layers/materials | Nondestructive sculpt/paint layers, matcap/PBR | [Phase 06](tasks/phase-06-artist-workflow-and-ui.md) |
| Interchange | OBJ, STL, PLY, glTF/GLB, 3MF; USD later | [Phase 07](tasks/phase-07-interoperability-and-production.md) |
| AI/agents | Inspection, proposals, previews, approvals, provenance | [Agent architecture](planning/ai-cli-mcp-sdk.md) |
| CLI/MCP | Headless command/query surface, tools and resources | [Phase 08](tasks/phase-08-agent-platform.md) |
| SDK/plugins | Versioned contract, WASM sandbox, extension governance | [Phase 09](tasks/phase-09-sdk-and-extensions.md) |
| Platforms/releases | Desktop, browser, mobile feasibility and signed delivery | [Releases](RELEASES.md) |
| Device ecosystem | Stylus/3D controllers, scanners, edge workers, spatial workflows | [Phase 11](tasks/phase-11-scale-and-ecosystem.md) |
| Continuous quality | Security, compatibility, architecture, feedback and operations | [Phase 12](tasks/phase-12-continuous-operations-and-evolution.md) |

## Scope and completion
The initial product scope and future scope are distinct. P0/P1 define the first usable and production sculpting workflow; P2/P3 and Phase 11 candidates expand when dependencies and evidence support them. A candidate does not become committed scope solely because it appears in this inventory.

No control is complete because it renders, has a tooltip, or calls a placeholder. Each sign-off includes a real workflow, failure handling, undo/redo/persistence where applicable, tests, platform/input validation, docs, independent review and >=9/10 evidence. The agent coordinator continually advances all ready work.

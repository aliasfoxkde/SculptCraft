# Tasks

This is the execution source of truth. IDs remain stable. Every task states complexity, dependencies, agent profile, deliverable and acceptance evidence. XL epics must be decomposed before assignment.

## Complexity
- XS: under two hours; one tightly bounded edit/verification.
- S: up to one focused day; isolated output.
- M: one to three days; bounded component/integration.
- L: three to five days; split before assignment.
- XL: epic/uncertain exploration; never one implementation task.

## Phase files
| Phase | Task list | Focus |
|---|---|---|
| 00 | [Inception/governance](tasks/phase-00-inception-and-governance.md) | Repo, policy, GitHub setup |
| 01 | [Architecture/feasibility](tasks/phase-01-architecture-and-feasibility.md) | Domain, UI/render, mesh/SDF, storage, benchmark |
| 02 | [App skeleton](tasks/phase-02-application-skeleton.md) | Workspace, lifecycle, viewport, command |
| 03 | [Mesh/viewport](tasks/phase-03-mesh-and-viewport.md) | Mesh model, selection, camera, import |
| 04 | [Sculpting](tasks/phase-04-sculpting-core.md) | Stroke, brushes, pressure, symmetry, masks |
| 05 | [SDF/CSG](tasks/phase-05-sdf-and-csg.md) | Volume, booleans, resolution, conversion |
| 06 | [Artist workflow/UI](tasks/phase-06-artist-workflow-and-ui.md) | Layers, multires, materials, access |
| 07 | [Interoperability](tasks/phase-07-interoperability-and-production.md) | Formats, retopo, baking, validation |
| 08 | [Agent platform](tasks/phase-08-agent-platform.md) | CLI, MCP, AI and governance |
| 09 | [SDK/extensions](tasks/phase-09-sdk-and-extensions.md) | API, WASM sandbox, extension library |
| 10 | [Platform/release](tasks/phase-10-platform-and-release.md) | Packages, signing, promotion |

## Status model
proposed → ready → in progress → blocked / in review → complete; deferred is explicit. Complete means reviewed code/docs and acceptance evidence. Task status does not alone sign off a feature.

## Agent selection
XS/S static docs/config/fixture/settled API tests to generalists with clear file ownership. M domain/application tasks to experienced Rust agents. Geometry/UI tasks to specialists. L/XL architecture, concurrency, persistence, security and release work is decomposed by an architect into independent specialist tasks.

## Current
Phase 00 materials are prepared on the planning branch. GitHub settings and first CI run remain to verify. Implementation has not started. Next engineering work is phase 01.

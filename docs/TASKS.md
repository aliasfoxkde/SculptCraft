# Tasks and Work Packages

This catalogue currently contains **122 parent work packages across Phases 00–12**. These are planning units, not all leaf-level assignments. Many M-sized entries in the original plan are too broad for a constrained agent; they must be decomposed before dispatch according to [the task contract](agentic/task-contract.md).

## Complexity
- **XS:** under two hours; one precise change or verification.
- **S:** up to one focused day; one small, verifiable deliverable.
- **M:** one to three days; a work package that must be decomposed before constrained-agent assignment.
- **L:** three to five days; an epic/work package; decompose before implementation.
- **XL:** multi-week/uncertain outcome; discovery and child planning only, never direct implementation assignment.

Leaf tasks should normally be XS/S. A parent SC ID remains stable; add child suffixes for executable leaves.

## Phase index

| Phase | Work-package list | Focus |
|---|---|---|
| 00 | [Inception/governance](tasks/phase-00-inception-and-governance.md) | Repository and project control plane |
| 01 | [Architecture/feasibility](tasks/phase-01-architecture-and-feasibility.md) | Domain, UI/render, mesh/SDF, storage, benchmarks |
| 02 | [Application skeleton](tasks/phase-02-application-skeleton.md) | Rust core, native/web, project, CLI/MCP smoke |
| 03 | [Mesh/viewport](tasks/phase-03-mesh-and-viewport.md) | Mesh, selection, camera, primitives/import |
| 04 | [Sculpting](tasks/phase-04-sculpting-core.md) | Stroke, brushes, pressure, symmetry, masks |
| 05 | [SDF/CSG](tasks/phase-05-sdf-and-csg.md) | Volumes, booleans, resolution, conversion |
| 06 | [Artist workflow/UI](tasks/phase-06-artist-workflow-and-ui.md) | Layers, multires, materials, accessibility |
| 07 | [Interoperability](tasks/phase-07-interoperability-and-production.md) | Formats, retopo, baking, validation |
| 08 | [Agent platform](tasks/phase-08-agent-platform.md) | CLI, MCP, AI and governance |
| 09 | [SDK/extensions](tasks/phase-09-sdk-and-extensions.md) | SDK, sandbox, extension operations |
| 10 | [Platform/release](tasks/phase-10-platform-and-release.md) | Packages, signing, staging, production |
| 11 | [Scale/ecosystem](tasks/phase-11-scale-and-ecosystem.md) | Devices, edge compute, collaboration, assets |
| 12 | [Continuous operations](tasks/phase-12-continuous-operations-and-evolution.md) | Health, security, compatibility, feedback, improvement |

## Execution status

Once a GitHub Project/issue workflow exists, GitHub work items track leaf-task ownership, status, blocked-by relations, PR, CI and evidence. These documents retain durable work-package scope and acceptance contracts. Until then, the coordinator updates phase docs and current memory.

Statuses: proposed, ready, in progress, blocked, in review, complete, deferred. Complete means reviewed and evidenced. Feature completion additionally requires its independent scorecard.

## Scheduling

Select all dependency-ready work across phases. Prioritize critical-path blockers, high leverage, user value, risk reduction and independent parallel work. Do not run the roadmap as one serial phase queue. If an issue is blocked, work another available lane.

See [orchestration model](AGENTIC.md), [task contract](agentic/task-contract.md), and [dependency graph](agentic/dependency-and-parallelism.md).

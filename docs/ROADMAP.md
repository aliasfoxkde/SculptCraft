# Roadmap

Phase-gated rather than date-driven; dates follow architecture/capacity evidence.

| Phase | Outcome | Exit gate |
|---|---|---|
| 00 Inception/governance | Product plan, research, policies, handoff | Human accepts direction and repo setup |
| 01 Architecture/feasibility | Domain, ADRs, UI/render/geometry/storage spikes | Major risks measured and decisions reviewed |
| 02 Application skeleton | Rust workspace, lifecycle, command path, native/web viewport | Both targets create/render/undo/save/reopen |
| 03 Mesh foundation | Mesh model, camera, picking, primitives/import | Correct edits and measured scene performance |
| 04 Sculpting core | Stroke/brush/pressure/symmetry/masks/history | Core sculpt workflow passes behavior/UX/perf gates |
| 05 SDF/CSG | Sparse volumes, booleans, preview and conversion | Fidelity and memory behavior measured |
| 06 Artist workflow/UI | Layers, multires, dynamic topology, materials, access | P0/P1 GUI elements reach 9/10 |
| 07 Interoperability | Import/export, retopo, bake, validation | No silent loss in representative round trips |
| 08 Agent platform | CLI, MCP, AI proposals and approval | Same commands across human/agent clients |
| 09 SDK/extensions | Versioned API, WASM plugin sandbox/library | Sample plugin safely install/use/revoke/remove |
| 10 Platform/release | Native/web/mobile feasibility, signing/staging | Release candidate passes all gates |
| 11 Scale/future | Collaboration, remote compute, advanced DCC/AI | Separate product/architecture approval |

## Milestones
- M0 planning baseline on review branch; no implementation.
- M1 architecture ADRs accepted.
- M2 native+web vertical slice: primitive, typed edit, undo/redo, save/reopen.
- M3 sculpting MVP with pressure, symmetry, history and export.
- M4 hybrid mesh/SDF exchange.
- M5 CLI/MCP parity.
- M6 public beta, platform artifacts, project format and support process.
- M7 stable 1.0 with P0 features >=9/10 and release gates passed.

No phase advances by calendar alone. See [task index](TASKS.md).

# Planning

## Product thesis
SculptCraft should be a focused, high-performance, artist-first sculpting system that is open, portable, automation-ready and agent-native. Differentiation is not raw ZBrush feature count; it is a strong sculpting loop plus a modern architecture for artists and software agents.

## Primary loop
Create/import a base mesh, primitive or volume → sculpt → combine forms non-destructively → refine topology/detail/masks/layers/materials → validate/export → optionally use AI to inspect/propose bounded edits through the same typed operation layer.

## Strategic sequence
1. Plan and prove: domain, architecture, clean-room rules, feasibility spikes, benchmarks, licenses.
2. Skeleton: tested Rust workspace, app shell, project lifecycle, command/undo, native and web viewport.
3. Mesh sculpting foundation: mesh, camera, selection, brush, pressure, symmetry, history.
4. Volume modeling: sparse SDF/voxel, CSG, preview, conversion, remesh.
5. Production workflow: layers, multires, dynamic topology, masks, materials, formats, retopo.
6. Agent platform: CLI, MCP, AI, previews, permission and audit.
7. Extensibility: SDK, sandboxed plugins, extension library, tutorials, access/localization.
8. Scale: mobile, collaboration, remote compute and pipeline integration when justified.

## Target users
Digital sculptors, character/creature artists, miniature/3D-print makers, concept artists, AI-assisted base-mesh refiners, technical artists, pipeline developers and agents.

## MVP boundary
A sculpting workstation, not a full DCC. Core: sculpting, polygon/volume modeling, project lifecycle, feedback materials/rendering and reliable interchange. Full UV suite, rigging, animation, simulation, compositing, collaboration and marketplace are later scope.

## Constraints
- Domain/document core independent of GUI, GPU, OS, provider and transport.
- Mesh and SDF are complementary first-class representations.
- Every edit typed, validated, undoable and attributable.
- Cloud identity not required for local authoring.
- Browser evaluation fast; local files remain user-owned/offline.
- Low-power devices get explicit quality tiers; microcontrollers are not assumed to run dense sculpting.
- No marketplace/account/cloud collaboration before core value.

## Measures
Complete create/import-to-export sculpt workflow; responsive brush/viewport on reference scene; faithful save/reopen; visible mesh/SDF conversion error; same commands via GUI/CLI/MCP; useful offline browser demo; every GUI feature >=9/10; automated quality/security/provenance.
See [product vision](planning/product-vision.md), [domain model](planning/domain-model.md), [architecture](planning/system-architecture.md), [AI/CLI/MCP](planning/ai-cli-mcp-sdk.md), [platform](planning/platform-strategy.md), [GUI inventory](planning/gui-inventory.md).

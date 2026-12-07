# Planning

## Product thesis

SculptCraft is a focused, high-performance, artist-first sculpting system that is open, portable, automatable, extensible and agent-native. Differentiation is the quality of the sculpting loop and the architecture serving artists, automation and AI—not raw feature-count parity with an incumbent.

## Product loop

Create/import base mesh, primitive or volume → sculpt → compose forms nondestructively → refine topology/detail/masks/layers/materials → validate/export → optionally use an AI agent to inspect and propose bounded edits through the same typed operation layer.

## Execution model

The program is continuously agentic. A coordinator owns the task graph and integration while specialists execute independent work. Agents decompose medium/large work packages, make reversible evidence-backed decisions, implement and review, then select the next ready work automatically. Phase gates block only dependent work; they do not require human sign-off or freeze unrelated work. See [agentic execution](AGENTIC.md).

## Strategic workstreams

- Foundation: product/domain model, persistence, typed commands, renderer/UI, CI and local project lifecycle.
- Mesh sculpting: topology, input/strokes, brushes, symmetry, masks, multires and retopology.
- Volume modeling: sparse SDF, CSG, preview, extraction and conversion.
- Artist workflow: UI, layers, materials, accessibility, tablet/mobile and usability.
- Interoperability: import/export, validation, baking and downstream pipelines.
- Agent platform: CLI/MCP from the earliest command core, then safe AI and agent recipes.
- Extensibility: versioned SDK, sandboxed plugins, signed extension and asset ecosystem.
- Delivery/operations: desktop/web releases, staging, provenance, security and continuous quality.
- Ecosystem/scale: peripherals, scanners, edge compute, collaboration and immersive workflows when justified.

These workstreams run in parallel when their interface dependencies are satisfied. Phase numbers denote maturity, not a rigid serial schedule.

## Target users

Digital sculptors, character/creature artists, miniature/3D-print makers, concept artists, AI-assisted base-mesh refiners, technical artists, pipeline developers and agents.

## Product scope

Core product: sculpting, polygon/volume modeling, project lifecycle, useful material/render feedback, and dependable interchange. Later expansion includes retopology/baking depth, mobile/tablet, devices, edge compute, collaboration and extension ecosystems. Full UV authoring, rigging, animation, simulation and advanced DCC capabilities remain separate scoped product decisions backed by user evidence.

## Constraints

- Rust-first domain/application logic, independent of GUI, GPU, OS, model provider and transport.
- Mesh and SDF are complementary first-class geometry representations.
- Every edit is typed, validated, undoable and attributable.
- Local authoring works offline without mandatory account/cloud.
- AI/plugin capabilities are optional, permissioned and auditable.
- Browser is a fast evaluation path; local project ownership and exportability remain first-class.
- IoT means secure device/peripheral and opt-in edge-compute integration, not indiscriminate network exposure or assuming microcontrollers run dense sculpting.
- No marketplace, collaboration server or cloud account requirement before local product value is proven.

## Success measures

A complete create/import-to-export sculpt workflow; measured responsive brush/viewport behavior; reliable save/reopen and migrations; visible mesh/SDF fidelity contracts; shared GUI/CLI/MCP commands; useful browser demo; secure extensibility; every signed-off feature >=9/10; reproducible signed releases; continuous operational health.

Detail: [product vision](planning/product-vision.md), [domain model](planning/domain-model.md), [architecture](planning/system-architecture.md), [agent/automation interfaces](planning/ai-cli-mcp-sdk.md), [platform](planning/platform-strategy.md), [GUI inventory](planning/gui-inventory.md).

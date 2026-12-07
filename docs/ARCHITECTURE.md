# Architecture

## Direction
Shared deterministic Rust application core with thin native, browser, CLI, MCP and plugin adapters. Document semantics stay independent of UI/input/rendering. Polygon mesh and SDF volume are first-class with explicit conversion operations.

**Provisional candidates only:** wgpu renderer, egui/eframe UI, rmcp MCP SDK, Wasmtime/WASM plugin host, versioned package project format. Phase 01 prototypes decide.

## Layers
1. Presentation: workspace, panels, viewport, shortcuts, pointer/stylus/touch, accessibility.
2. Application services: lifecycle, commands, tool state, jobs, progress and notifications.
3. Domain: project/document/scene, geometry refs, brushes/strokes, layers, masks, modifiers, materials, history.
4. Geometry engines: mesh topology, BVH/spatial query, SDF/voxel, CSG, remesh, retopology.
5. Rendering: scene extraction, viewport, overlays, shaders/materials, offscreen bake/render.
6. Persistence/interchange: project package, import/export, migrations, asset provenance.
7. Automation: CLI, MCP, AI adapters, SDK and sandboxed plugins.

## Workspace candidates
`sculptcraft-domain`, `sculptcraft-commands`, `sculptcraft-mesh`, `sculptcraft-volume`, `sculptcraft-sculpt`, `sculptcraft-render`, `sculptcraft-ui`, `sculptcraft-storage`, `sculptcraft-formats`, `sculptcraft-app`, `sculptcraft-cli`, `sculptcraft-mcp`, `sculptcraft-ai`, `sculptcraft-plugin-api`, `sculptcraft-plugin-host`, `sculptcraft-testkit`. Names are options, not a reason to make one crate per concept; start small and split when there is a real consumer/boundary.

## Command flow
Every client submits a typed intent. Services validate authorization, revision, parameters and resource budget. A command runs inside a transaction, records a journal/undo strategy, then invalidates render snapshots. Background jobs operate on snapshots and commit only if source revision is still current.

## Geometry
Mesh is needed for topology-aware detail, retopo, UV, baking and interchange. SDF/volume supports smooth form composition and resolution-flexible blockout. Avoid dense cubic storage by default; benchmark sparse bricks/adaptive structures. Mesh and SDF Boolean guarantees differ; never promise manifold output without validation.

## Quality attributes
Responsive UI, bounded/cancellable operations, explicit failures, deterministic/undoable mutation, native/WASM behavior parity, robust file recovery, and no direct unvalidated document mutation by AI/plugins.

Detail: [system architecture](planning/system-architecture.md), [domain model](planning/domain-model.md), [AI/CLI/MCP](planning/ai-cli-mcp-sdk.md), [technology spikes](research/technology-spikes.md), [decision log](knowledge/decision-log.md).

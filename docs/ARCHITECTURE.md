# Architecture

## Direction

Shared deterministic Rust application core with thin native, browser, CLI, MCP and plugin adapters. Document semantics stay independent of UI/input/rendering. Polygon mesh and SDF volume are first-class, with explicit conversions.

**Provisional candidates:** wgpu renderer, egui/eframe UI, rmcp MCP SDK, Wasmtime/WASM plugin host, versioned package project format. Phase 01 agents must prototype, decide and record ADRs; they do not wait for a product-owner meeting for reversible technical choices.

## Logical layers

1. Presentation: workspace, panels, viewport, shortcuts, pointer/stylus/touch, accessibility.
2. Application: document lifecycle, command dispatch, tool state, background jobs, progress, notifications.
3. Domain: project/document/scene, geometry references, brushes/strokes, layers, masks, modifiers, materials and history.
4. Geometry: mesh topology/BVH, SDF/voxel, CSG, remesh and retopology.
5. Rendering: scene extraction, viewport, overlays, shaders/materials, offscreen bake/render.
6. Persistence/interchange: project package, import/export, migrations and asset provenance.
7. Automation: CLI, MCP, AI adapters, SDK and sandboxed plugins.

## Candidate workspace

Candidate crates: domain, commands, mesh, volume, sculpt, render, UI, storage, formats, app, CLI, MCP, AI, plugin API/host and testkit. Names do not mandate one crate per concept. Start with deep cohesive modules and split only when consumers, change cadence or test isolation justify it.

## Shared command capability

All client types (GUI, CLI, MCP, AI, plugins and SDK consumers) submit typed commands/queries through one application capability layer. The command contract includes revision, target IDs, permissions, validated parameters, resource budget, cancellation, transaction semantics, result and undo policy. No adapter can mutate document memory directly.

Establish the command and document contracts in the skeleton. Add a minimal CLI and MCP inspection/command smoke path early; comprehensive automation arrives in Phase 08. This prevents agent integration becoming a late bolt-on.

## Concurrency and data integrity

UI/render stay responsive during geometry work. Background operations consume immutable snapshots, expose progress/cancel/budget, and commit only if the source revision is still current. Authoritative mutations serialize through one coordinator and commit atomically. Undo/redo targets committed transactions. Partial geometry must never become authoritative after cancellation or failure.

## Mesh and SDF

Mesh supports topology-aware editing, retopo, baking and interchange. SDF/volume supports fluid form composition and resolution-flexible blockout. Prototype sparse storage; dense cubic grids are not the default. Representation-specific algorithms stay behind stable interfaces. Conversion reports approximation, resolution and attribute limitations.

## Agent-facing architecture quality

Prefer deep modules (small interfaces with substantial behavior), explicit seams and adapters, clear domain language, and tests through public interfaces. Avoid layers that only pass calls through. Generate architecture-friction reports when code exists and actual change patterns can inform the audit. See [agentic orchestration](AGENTIC.md).

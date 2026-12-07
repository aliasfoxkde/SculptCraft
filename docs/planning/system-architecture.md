# System Architecture

GUI (native/web), CLI, MCP, SDK and plugins must adapt shared application services; no adapter has privileged document mutation. All callers pass typed command validation, capability checks and revision validation.

## Logical layers
1. Presentation: panels, viewport, shortcuts, keyboard/stylus/touch, accessibility.
2. Application: lifecycle, command dispatch, tool state, background jobs, progress.
3. Domain: scene/document, geometry refs, brush/strokes, layers, masks, modifiers, materials/history.
4. Geometry: mesh topology/BVH, SDF/voxel, CSG, remesh, retopo.
5. Rendering: snapshots, viewport, overlays, materials/shaders, offscreen render/bake.
6. Persistence/interchange: project package, import/export, migration, assets.
7. Automation/extensions: CLI, MCP, AI, SDK, plugin sandbox.

## Renderer/UI
wgpu is a candidate for common native/browser rendering. Separate scene extraction, viewport, overlays, material resources, offscreen jobs and GPU lifecycle. Prototype egui/eframe first; test docking, viewport embed, pressure/tilt, focus, accessibility, touch, DPI, multiwindow and WASM. Compare only where it shows a meaningful gap. Domain types never expose backend internals.

## Commands/concurrency
Commands include schema/version, operation ID, document revision, target IDs, parameters, permission, budget, cancellation, result warnings and undo strategy. Commit atomically. Long jobs work on snapshots; stale results are rejected. UI remains responsive.

## Persistence
Prototype versioned package with manifest, document graph, assets, preview/checksums and optional operation journal/checkpoints. Atomic save, recovery, bounded decompression, validation, migrations. Avoid raw Rust memory layout as durable format.

## Geometry
Mesh and SDF operations remain representation-specific behind stable interfaces. Hybrid objects can carry both with explicit active editing state. Conversion reports fidelity/attribute loss. Crate splits are justified by real consumers, not named concepts.

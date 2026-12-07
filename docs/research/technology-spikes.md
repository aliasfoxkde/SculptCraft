# Technology and Feasibility Spikes

A candidate is not accepted because a README claims portability. Build a realistic viewport/input/file slice.

## Renderer: wgpu candidate
Test native Vulkan/Metal/D3D12/OpenGL and browser WebGPU/WebGL2 paths; dense mesh, overlays, brush cursor, resize/high DPI, device loss, memory pressure, buffer updates, compute and backend limits. Publish feature matrix plus first-frame/steady-state results.

## UI: egui/eframe candidate
Test docking, viewport embedding, high-frequency input, stylus pressure/tilt, keyboard focus, screen reader labels, touch, DPI and WASM. Compare Slint, Iced, Bevy UI or Tauri only if prototype exposes a substantive gap.

## Mesh
Compare Rust topology/data structures (half-edge/indexed faces, attribute domains, adjacency, BVH) and one real operation. Test manifoldness, queries, subdivision/remesh, numerical robustness, memory and license. Any non-Rust dependency requires safe isolation and explicit pure-Rust claim review.

## SDF
Compare sparse bricks, sparse/adaptive octrees, narrow-band and clipmaps. Prototype smooth Boolean, transform, sampling, ray march, incremental update, extraction, cancel, CPU/GPU memory.

## Storage
Prototype versioned project container with manifest/schema, doc graph, assets, checksums, optional journal/checkpoints, atomic save/recovery/migrations. Test corrupted entries, decompression bombs, traversal, malformed manifest and partial write.

## Formats
Initial candidates glTF/GLB (scene/material), OBJ (mesh interchange), STL (fabrication), PLY (point/attribute), 3MF (print). USD later after dependency/schema/license review. Test axis, scale, normals, transforms, units, colors, material and unsupported data.

## MCP/plugins
Evaluate rmcp local stdio and Wasmtime Component Model after command API exists. Test permissions, quotas, resource use, cancellation, stale state, denial and cleanup.

Each spike outputs sources, benchmark, feature matrix, failure cases, security/license assessment, recommendation and ADR.

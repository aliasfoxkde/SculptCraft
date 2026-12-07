# Platform Strategy

## Priority order
1. Desktop native (Windows/Linux/macOS) is primary authoring and performance reference.
2. Browser WebAssembly CSR demo is fast evaluation path and local-first.
3. Android is experimental after tablet/stylus/touch/memory/lifecycle proof.
4. iOS/iPadOS future pending framework and distribution feasibility.
5. ARM/edge as supported targets; phones/tablets may review/edit or provide jobs. Do not assume microcontrollers can sculpt dense geometry.

Normalize mouse, keyboard, touch, stylus, trackpad and future 3D input while preserving pressure/tilt/rotation/buttons/timestamps. Adaptive quality profiles may tune previews, brush evaluation, volume resolution, GPU budgets and background concurrency; never silently reduce saved detail.

Web delivery should be static app shell + WASM + assets; no mandatory server sessions. Service-worker updates only after data safety is proved. Browser storage is not a backup. Mobile validation covers memory pressure, lifecycle, file pickers, input fidelity, safe areas and app packaging.

Future edge workers may render/bake/analyze remotely, but jobs are versioned, cancellable and tied to a document revision; no remote edit silently mutates local project.

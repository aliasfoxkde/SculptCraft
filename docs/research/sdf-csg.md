# MagicaCSG, Sculptura and SDF/CSG

## Identification
The remembered realtime object/volume merge tool likely is **MagicaCSG** by Ephtracy. Its official page describes a nondestructive Signed Distance Field modeler and path tracer with scene/instancing, independent volume resolution, subgroup Boolean operations, trim, transforms, sweep/curve/glyph shapes and mesh-SDF prototype support.

This is not ordinary polygon joining/welding; its core is implicit-field composition through CSG.

## MagicaCSG
As seen 2026-12-07, official page labels Beta 0.7.6. Free demo uses a noncommercial personal license; beta updates via Patreon; Windows 64-bit/OpenGL 4.6 listed. Treat as research reference, not embeddable dependency. Do not redistribute code/assets/demo.

## Sculptura
Sculptura 2 is a close SDF-volume comparison: independent volume layers, different resolutions, vector painting, ray-marched display, GPU acceleration and path-traced output. Official site recommends iPad M1 or later and states no current Android plans.

## SculptCraft implications
- Mesh and SDF are separate first-class geometry representations.
- Scene/group ops: union, subtract, intersect, smooth blend, trim and supported deformation.
- Resolution belongs to volume/operation context, is visible and estimated.
- Mesh→SDF requires inside/outside classification, bounds, sampling and error contract.
- SDF→mesh needs surface extraction, resolution/error target, normals, attribute transfer and validation.
- Boolean preview is cancellable; committing is a transaction.
- Use sparse/adaptive storage, not dense cubic allocation by default.
- Brushes target both representations only when semantics match.

## Phase 01 questions
Compare sparse bricks/octrees/narrow-band/clipmaps; benchmark booleans; compare ray marching and extraction; test precision, deterministic tolerances, layer/attribute transfer; establish memory ceilings and CPU fallback. No SDF storage choice is made before measured prototype.

# Competitive and Reference Landscape

**Snapshot 2026-12-07; this is a workflow scan, not an exhaustive hands-on benchmark.**

| Product | Role / observations | What to learn |
|---|---|---|
| ZBrush | High-density sculpting benchmark, specialized brushes and production workflows | Brush feel, detail density, masks/polygroups, non-destructive workflows; do not copy protected expression |
| Autodesk Mudbox | Mature sculpt/paint/layers/retopo workflows; Autodesk discontinued it on 2026-11-07 | Historical production patterns, not active new-purchase competitor |
| SculptGL | Browser/WebGL sculpting; upstream archived and maintainer states development stopped | Basic viewport/brush interactions and low-friction web workflow |
| Nomad Sculpt | iOS/Android, Windows/macOS; polygon sculpting/painting, multires, voxel remesh, Dyntopo and layers | Mobile interaction, layer model, topology controls |
| Sculptura 2 | iPad SDF/volume sculptor with independent volume layers, GPU and ray/path tracing | Artist-friendly volume sculpting and resolution controls |
| Putty3D | iOS/iPad sculpt sketchpad with stylus support and OBJ/STL export | Fast start and stylus workflow |
| MeshMolder | Digital clay sculptor; vendor page offers a free download and legacy Windows/OpenGL requirements | Simple sculpt tool UX; revalidate current builds |
| Blender | Open-source general DCC with masks, face sets, remesh, Dyntopo, multires | Breadth, interoperability and remesh caveats; avoid DCC scope creep |
| Substance 3D Modeler | Desktop/VR clay sculpting and hard-surface assembly | Gesture/clay and parametric form workflows |
| 3DCoat | Voxel/surface sculpt, paint, retopo and bake suite | End-to-end production pipeline |
| TopoGun | Dedicated retopology tool using guide-based workflows | Retopo is an adjacent production discipline |
| Adobe Dimension | Product staging/rendering, not dedicated sculpting; new Dimension beta targets staging/CAD/OpenUSD/OpenPBR | Scene organization, lighting, camera and presentation |
| MagicaCSG | Nondestructive SDF modeler/path tracer with Boolean composition | Live form composition and per-volume resolution |

## Strategic observations
Mesh and SDF are complementary: Nomad/Blender show polygon workflows; Sculptura/MagicaCSG show implicit fields. Support both with explicit conversions. Blender already provides broad hobbyist sculpting; differentiation should be focused performance, SDF composition, agent operations, cross-platform UX and pipeline interoperability.

## Workflow benchmarks
1. Primitive → additive/subtractive sculpt → smooth → save/reopen → STL.
2. Imported/generated mesh → detail → layers/masks → glTF/OBJ.
3. SDF primitives → smooth union/subtract/intersect → mesh extraction.
4. High-density sculpt → retopo → detail projection/bake.
5. Tablet: create/sculpt/undo/tool switch/frame/save/export.
6. Agent: inspect/propose/preview/approve/validate/undo/export.

# Research

**Snapshot:** 2026-12-07. Recheck availability and versions before final decisions.

- [Landscape](research/landscape.md) — direct sculptors, volume modelers, retopology and adjacent tools.
- [SculptGL](research/sculptgl-reference.md) — archive/license/behavior reference and clean-room boundary.
- [MagicaCSG and SDF/CSG](research/sdf-csg.md) — likely realtime merging tool and technical model.
- [Technology spikes](research/technology-spikes.md) — renderer, UI, geometry, storage, automation, plugin.
- [Agent skills](research/agent-skills.md) — Matt Pocock, Cursor pstack, AStack and StoryTold.
- [OxyBrush audit](research/oxybrush-audit.md) — architecture, sculpting scope, automation, SDF/CSG, browser/mobile readiness and landing-page critique.
- [Sources](research/sources.md) — evidence register.

## Key findings
1. Upstream SculptGL was archived in January 2026; MIT-licensed and useful as behavior reference, not Rust architecture template.
2. MagicaCSG likely matches the remembered realtime merge tool; it is nondestructive SDF composition, not polygon welding.
3. Autodesk discontinued Mudbox on 2026-11-07; historical workflow reference only.
4. Sculptura is a strong SDF/volume reference; Nomad demonstrates mobile polygon sculpting/layers/topology.
5. Blender is a major open-source sculpting/interchange reference, but avoid broad DCC scope.
6. StoryTold ArtCraft issue #2160 is an open proposal, not an existing SculptCraft implementation. TextureCraft/Craft Libraries are adjacent Rust references.
7. wgpu and egui/eframe are candidates, not accepted stack decisions until realistic spikes pass.

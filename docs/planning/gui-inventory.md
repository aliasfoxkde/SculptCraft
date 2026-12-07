# GUI and Interaction Inventory

Canonical list of planned visible controls. IDs are stable for issues, tests, screenshots and feature scorecards. Priority: P0 = vertical slice; P1 = early sculpt release; P2 = production workflow; P3 = future. All begin as planned. Change status only with rationale.

## Application shell
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-APP-001 | Application menu | P0 | File/edit/view/workspace/help actions |
| UI-APP-002 | Document tabs | P1 | Switch/reorder/dirty state/recovery |
| UI-APP-003 | Main toolbar | P0 | Contextual tool and active state |
| UI-APP-004 | Command/search palette | P1 | Fuzzy search, keyboard navigation, recents |
| UI-APP-005 | Workspace selector | P1 | Save/restore layout |
| UI-APP-006 | Dock handles/splitters | P1 | Resize/rearrange persistently |
| UI-APP-007 | Panel visibility | P0 | Toggle and restore defaults |
| UI-APP-008 | Status bar | P0 | Document, selection, progress, warnings |
| UI-APP-009 | Notification center | P1 | Actionable errors/completions |
| UI-APP-010 | Shortcut editor | P2 | Search/conflicts/reset/import/export |
| UI-APP-011 | Preferences | P1 | Categories, validation, reset |
| UI-APP-012 | Theme selector | P1 | Light/dark/high contrast |
| UI-APP-013 | Recent projects | P0 | Recent/pinned/missing/recovery |
| UI-APP-014 | Welcome screen | P0 | New/open/import/examples/recent |
| UI-APP-015 | Help/about | P1 | Version/licenses/docs/diagnostics |

## Document and scene
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-DOC-001 | New project dialog | P0 | Templates, units, initial geometry |
| UI-DOC-002 | Open/import dialog | P0 | Detection, preview, options, malformed input |
| UI-DOC-003 | Save/save-as | P0 | Atomic save, overwrite confirm, path validation |
| UI-DOC-004 | Autosave/recovery indicator | P1 | Clear state and crash recovery |
| UI-DOC-005 | Project settings | P1 | Units, scale, color, schema |
| UI-SCENE-001 | Scene hierarchy/outliner | P0 | Group/reorder/rename/hide/lock/select |
| UI-SCENE-002 | Object visibility | P0 | Viewport/export consistency |
| UI-SCENE-003 | Object lock | P0 | Prevent accidental edits |
| UI-SCENE-004 | Object add menu | P0 | Supported mesh/SDF/curve/light/camera |
| UI-SCENE-005 | Rename/metadata | P0 | Stable identity independent of label |
| UI-SCENE-006 | Transform gizmo | P0 | Move/rotate/scale with undo |
| UI-SCENE-007 | Numeric transforms | P1 | Units and local/world modes |
| UI-SCENE-008 | Pivot/origin | P1 | Set/reset with clear semantics |
| UI-SCENE-009 | Group/parent | P1 | Transform inheritance |
| UI-SCENE-010 | Duplicate/delete | P0 | Correct references and safe deletion |

## Viewport and navigation
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-VIEW-001 | 3D viewport | P0 | Stable interactive render and selection |
| UI-VIEW-002 | Orbit | P0 | Predictable pivot and input mapping |
| UI-VIEW-003 | Pan | P0 | Consistent mapping |
| UI-VIEW-004 | Zoom/dolly | P0 | Smooth, bounded, focus-aware |
| UI-VIEW-005 | View cube/axis widget | P1 | Standard and isometric views |
| UI-VIEW-006 | Projection selector | P1 | Perspective/orthographic transition |
| UI-VIEW-007 | Frame selection/all | P0 | Correct bounds and framing |
| UI-VIEW-008 | Grid/floor | P0 | Units/origin/configuration |
| UI-VIEW-009 | World axes | P0 | Clear orientation |
| UI-VIEW-010 | Wireframe overlay | P1 | Toggle and opacity |
| UI-VIEW-011 | Matcap/shading | P0 | Readable sculpt presets |
| UI-VIEW-012 | Material preview | P1 | Bounded accurate material behavior |
| UI-VIEW-013 | Clipping region | P2 | Slice/isolate/reset |
| UI-VIEW-014 | X-ray/transparency | P1 | Predictable select/occlusion |
| UI-VIEW-015 | Brush cursor | P0 | Radius/falloff/orientation feedback |
| UI-VIEW-016 | Symmetry guides | P1 | Visible axes/planes |
| UI-VIEW-017 | Selection outline | P0 | Accurate selection feedback |
| UI-VIEW-018 | Performance overlay | P2 | FPS/polycount/memory/GPU |
| UI-VIEW-019 | Viewport context menu | P1 | Keyboard-equivalent commands |
| UI-VIEW-020 | Screenshot/capture | P2 | Reproducible viewport output |

## Sculpting tools
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-SCULPT-001 | Brush/tool shelf | P0 | Categorized discoverable presets |
| UI-SCULPT-002 | Radius | P0 | World/screen sizing and pressure |
| UI-SCULPT-003 | Strength | P0 | Stable ranges and semantics |
| UI-SCULPT-004 | Falloff editor | P1 | Curves and presets |
| UI-SCULPT-005 | Stroke mode | P1 | Supported drag/anchored/space/spray |
| UI-SCULPT-006 | Stroke spacing | P1 | Predictable sampling |
| UI-SCULPT-007 | Alpha picker | P2 | Search and preview |
| UI-SCULPT-008 | Pressure mappings | P1 | Radius/strength/flow/tilt |
| UI-SCULPT-009 | Symmetry controls | P1 | Axial/radial and preview |
| UI-SCULPT-010 | Stabilization | P1 | Visible latency/smoothing trade-off |
| UI-SCULPT-011 | Brush preset manager | P1 | Versioned save/restore |
| UI-SCULPT-012 | Mask controls | P1 | Paint/erase/invert/clear/overlay |
| UI-SCULPT-013 | Hide/show selection | P2 | Isolate and restore |
| UI-SCULPT-014 | Stroke undo/redo | P0 | Transactional history |
| UI-SCULPT-015 | Brush search | P1 | Name/category/mode/shortcut |
| UI-SCULPT-016 | Tool parameter panel | P0 | Relevant settings and valid defaults |
| UI-SCULPT-017 | Favorites shelf | P2 | Custom quick access |
| UI-SCULPT-018 | Performance warning | P2 | Explain expensive settings |

## Mesh, topology and layers
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-MESH-001 | Mesh statistics | P1 | Counts and manifold status |
| UI-MESH-002 | Subdivision controls | P1 | Levels and memory budgets |
| UI-MESH-003 | Multires panel | P2 | Preserve detail between levels |
| UI-MESH-004 | Dynamic topology | P2 | Detail/refine/mask behavior |
| UI-MESH-005 | Voxel remesh dialog | P1 | Resolution estimate and warnings |
| UI-MESH-006 | Decimation controls | P2 | Target/error preview |
| UI-MESH-007 | Mesh repair panel | P2 | Holes/degenerates/normals/nonmanifold |
| UI-MESH-008 | Retopo workspace | P3 | Guides, snapping, patches, review |
| UI-MESH-009 | UV view | P3 | UV inspect/edit if in scope |
| UI-MESH-010 | Bake/transfer dialog | P3 | Source/target/maps/projection/validation |
| UI-LAYER-001 | Layer stack | P1 | Add/delete/rename/reorder/hide/duplicate |
| UI-LAYER-002 | Layer strength/opacity | P1 | Stable blend and preview |
| UI-LAYER-003 | Layer masks | P2 | Create/edit/invert/clear/link |
| UI-LAYER-004 | Modifier stack | P2 | Nondestructive evaluation and reorder |
| UI-LAYER-005 | Apply/bake operation | P2 | Confirmation and undo policy |
| UI-LAYER-006 | History timeline | P1 | Operation summaries/checkpoints |
| UI-LAYER-007 | Undo/redo controls | P0 | Correct labels and disabled states |
| UI-LAYER-008 | Snapshot/checkpoint | P2 | Label and restore revision |

## SDF and volume
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-SDF-001 | Volume layer list | P1 | Independent resolution/visibility/transform |
| UI-SDF-002 | SDF primitive palette | P1 | Supported implicit primitives |
| UI-SDF-003 | Boolean selector | P1 | Union/subtract/intersection stack |
| UI-SDF-004 | Smooth blend control | P1 | Range and preview |
| UI-SDF-005 | Resolution control | P1 | World/relative semantics and memory estimate |
| UI-SDF-006 | Volume bounds | P2 | Bounds and clipping |
| UI-SDF-007 | Mesh conversion dialog | P1 | Fidelity/error and attribute warnings |
| UI-SDF-008 | Field diagnostics | P2 | Sign/gradient/bounds/sampling |

## Materials and rendering
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-MAT-001 | Material picker | P1 | Search/preview/favorites |
| UI-MAT-002 | Material properties | P1 | PBR range validation |
| UI-MAT-003 | Matcap picker | P0 | Fast sculpt presets |
| UI-MAT-004 | Paint settings | P2 | Color/roughness/metalness/opacity |
| UI-MAT-005 | Color picker | P1 | Accurate entry/eyedropper/palette |
| UI-MAT-006 | Environment selector | P2 | HDRI preview/fallback |
| UI-MAT-007 | Render settings | P3 | Samples/denoiser/resolution/output |
| UI-MAT-008 | Color management | P2 | View transform/exposure |
| UI-MAT-009 | Material asset manager | P2 | Import/export/provenance |
| UI-MAT-010 | Texture/alpha preview | P2 | Channels/tiling/scale |

## Import/export and production
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-IO-001 | Import options | P0 | Scale/axis/normals/topology/colors |
| UI-IO-002 | Export options | P0 | Format settings/selection/coordinates |
| UI-IO-003 | Export presets | P2 | Named profiles and validation |
| UI-IO-004 | Asset validation | P2 | Manifold/normals/bounds/scale |
| UI-IO-005 | Print readiness | P3 | Thickness/watertight/units |
| UI-IO-006 | Batch export queue | P2 | Progress/cancel/per-item errors |
| UI-IO-007 | Interop preview | P2 | Compare export against source |

## AI, automation, extension, diagnostics
| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-AI-001 | AI assistant panel | P2 | Project-aware help and privacy status |
| UI-AI-002 | Provider/model selector | P2 | Capability/cost/privacy labels |
| UI-AI-003 | Agent action preview | P2 | Operations/targets/warnings/undo |
| UI-AI-004 | Approve/deny controls | P2 | Explicit scoped authorization |
| UI-AI-005 | Agent audit log | P2 | Actor/request/result/timing |
| UI-AI-006 | Generation/import panel | P3 | Prompt/provider/license provenance |
| UI-AI-007 | Workflow/recipe browser | P3 | Inspectable/versioned/permissioned jobs |
| UI-EXT-001 | Plugin manager | P2 | Install/disable/update/remove |
| UI-EXT-002 | Plugin permission screen | P2 | Capability grant/deny/revoke |
| UI-EXT-003 | SDK/API inspector | P3 | Version/interfaces/deprecations |
| UI-DIAG-001 | Diagnostics panel | P1 | Logs/GPU/memory/report |
| UI-DIAG-002 | Crash recovery screen | P1 | Restore/compare/discard/safe mode |
| UI-DIAG-003 | Performance profiler | P2 | Frame/brush/operation timing |

## Mobile, tablet and accessibility

Tablet authoring is a P0 product workflow. Phone layout is adaptive and initially prioritizes companion/light-editing operations.

| ID | Element | Priority | Acceptance |
|---|---|---:|---|
| UI-MOB-001 | Responsive tablet workspace | P0 | Desktop/tablet portrait/tablet landscape layouts; viewport remains dominant |
| UI-MOB-002 | Contextual tool/inspector drawers | P0 | Open/close/snap/resize without obscuring active work; restore layout |
| UI-MOB-003 | Touch quick toolbar | P0 | Reachable brush, size/strength, smooth/mask/invert, undo/redo |
| UI-MOB-004 | Gesture navigation | P0 | Orbit/pan/zoom/frame with discoverable, conflict-free gestures |
| UI-MOB-005 | Stylus event pipeline | P0 | Pressure, tilt, azimuth, twist, hover, eraser, side buttons where hardware exposes them |
| UI-MOB-006 | Finger/stylus arbitration | P0 | Stylus sculpts; finger navigation/UI defaults; configurable policy and palm suppression |
| UI-MOB-007 | Long-press contextual help | P1 | All primary controls discoverable without hover |
| UI-MOB-008 | Safe area/orientation handling | P1 | Portrait/landscape, cutouts, keyboard and system edge gestures |
| UI-MOB-009 | Phone compact/companion mode | P2 | Inspect, annotate, light edit, review agent proposals and control sessions |
| UI-MOB-010 | Mobile performance/lifecycle | P1 | Memory/thermal profile, suspend/resume, autosave, interrupted-work recovery |
| UI-A11Y-001 | Keyboard/focus navigation | P0 | Primary controls work without pointer |
| UI-A11Y-002 | Accessible labels/tooltips | P0 | Screen-reader-readable names and state |
| UI-A11Y-003 | High contrast | P1 | Distinguishable selection/mask/warnings |
| UI-A11Y-004 | UI scale | P1 | DPI/text scaling without clipping |
| UI-A11Y-005 | Reduced motion | P2 | Avoid unnecessary animation |

Each PR cites UI IDs, tests and scorecard evidence. Deferrals/removals preserve status and rationale. Expand the inventory when user testing exposes missing states.

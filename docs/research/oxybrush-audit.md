# OxyBrush Technical and Product Audit

**Audit date:** 2026-12-07  
**Repository:** [crisprintsstuff/OxyBrush](https://github.com/crisprintsstuff/OxyBrush)  
**Reviewed main commit:** f0b573878b1c779c65d2ab15ce001250da022986  
**Latest published release at audit time:** [v5.0.1](https://github.com/crisprintsstuff/OxyBrush/releases/tag/v5.0.1)

## Executive assessment

OxyBrush is a substantial, actively developed Rust desktop sculpting application. It is not just a proof of concept. It has a meaningful sculpting toolset, a modular Cargo workspace, an established project format, multi-platform desktop packaging, a headless CLI, a local MCP server, a Python client and sandboxed in-app WebAssembly plugins.

**It is not ready to be adopted unchanged as the application foundation for a browser-first WebOS, and it does not yet satisfy the full SculptCraft direction.** Its own roadmap still treats iPad build/polish as unfinished; the official release contains desktop artifacts but no browser application distribution; its WASM support is for plugins executed inside the native app, not a browser build of the app; and its procedural SDF/CSG experience is not yet a first-class shipped modeling system.

Recommendation: use OxyBrush as a high-value reference and possible upstream integration candidate, not as SculptCraft's unquestioned foundation. Re-evaluate code reuse only after a technical spike proves the core can be separated from desktop-host assumptions without compromising SculptCraft's mesh + SDF model.

This is a repository/source audit, not a claim that I built OxyBrush locally or completed hands-on artist usability testing. Scores below are provisional engineering judgments based on source, documentation, releases and issue tracker.

## Evidence snapshot

- The current README advertises 21 sculpting brushes, multiresolution, remeshing, retopology, poly editing, vertex color, 3D-printing tools, touch layouts, Python and WASM plugins. [README](https://github.com/crisprintsstuff/OxyBrush/blob/main/README.md)
- The workspace separates mesh, sculpt, history, IO, rendering, topology, VDB, document, MCP, plugin, CLI, updater and application concerns. [Cargo workspace](https://github.com/crisprintsstuff/OxyBrush/blob/main/Cargo.toml) · [Application crate](https://github.com/crisprintsstuff/OxyBrush/blob/main/crates/oxy-app/Cargo.toml)
- The [v5.0.1 release](https://github.com/crisprintsstuff/OxyBrush/releases/tag/v5.0.1) publishes Windows installer/portable, Linux Flatpak/portable, macOS universal DMG, Blender extension and checksums. It does not include a browser app, Android app or iPad app.
- The [roadmap](https://github.com/crisprintsstuff/OxyBrush/blob/main/docs/ROADMAP.md) marks touch groundwork complete but the iPad build, Apple Pencil/palm-rejection polish and TestFlight release unfinished.
- The [MCP guide](https://github.com/crisprintsstuff/OxyBrush/blob/main/docs/mcp.md) documents desktop loopback HTTP and stdio/headless transports, a broad tool surface, and desktop-only viewport/stroke operations.
- [Issue #722](https://github.com/crisprintsstuff/OxyBrush/issues/722) requests pre-built browser WASM distributions. [Issue #697](https://github.com/crisprintsstuff/OxyBrush/issues/697) asks for SDF boolean modeling with a real-time ray-marching renderer. These are open requests, not implemented features.
- The [landing page](https://crisprintsstuff.github.io/OxyBrush/) is a useful visual/marketing reference but has content-freshness and length issues described below.

## Provisional scorecard

| Dimension | Assessment | Score | Rationale |
|---|---|---:|---|
| Desktop sculpting workflow | Strong | 8/10 | Brushes, strokes, multires, masks, remesh, poly edit, retopology and 3D-print workflows |
| Mesh/topology foundation | Strong | 8/10 | Dedicated mesh/topology crates, remeshing, decimation, multires and face groups |
| Product architecture/modularity | Good, with host-coupling risk | 7/10 | Clear crate boundaries, but desktop app owns much of the UI/event/platform behavior |
| Persistence/interchange | Good | 8/10 | Native project format, autosave/recovery claims, broad mesh IO and checksummed releases |
| CLI automation | Useful but incomplete | 7/10 | Headless conversion/remesh/decimate/LOD/split; not every editor operation is a CLI command |
| MCP/agent control | Strong local integration | 8/10 | Scene/geometry inspection and edits, undo, change events and viewport interaction |
| SDK/plugin ecosystem | Good foundation | 7/10 | Versioned WASM host API and Python SDK; Python principally acts as an MCP client |
| First-class SDF/CSG modeling | Major gap | 2/10 | Voxel/VDB/remesh is not an editable procedural SDF/CSG graph |
| Browser app/WASM release | Not delivered | 1/10 | WASM is an in-app plugin runtime, not the browser application |
| Tablet/mobile product | Partial groundwork | 4/10 | Touch-oriented desktop layout exists; native iPad remains planned; no Android release found |
| Desktop release engineering | Good | 8/10 | Automated desktop packaging and checksums; signing and platform verification remain gaps |
| Landing page/product communication | Good visual direction, needs editing | 7/10 | Strong hero and cards, but long history, stale fallback copy and weak mobile navigation |

These are not benchmark scores or claims of parity with established sculpting products. They estimate readiness against SculptCraft's stated goals.

## What OxyBrush gets right

### 1. A real sculpting workflow

OxyBrush has moved well beyond basic brush deformation. The README documents sculpting brushes, editable strokes, masks, face groups, symmetry, subdivision levels, dynamic detail, voxel remesh, decimation, poly editing, retopology, deform tools, surface instances, fur/cloth workflows, 3D-print preparation and interchange.

This is an excellent source of workflow tests and user-facing behavior. Study interaction details and operation boundaries. Recreate behavior independently from observable functionality and clean-room specifications; do not copy proprietary wording, branding or assets.

### 2. Sensible Rust workspace separation

The workspace separates mesh, sculpt, history, document, IO, topology, rendering, MCP, plugin runtime, CLI, updater and app concerns. Shared unsafe-code restrictions and headless algorithm crates are good defaults.

The caution is that crate names alone do not prove a portable core. The application crate owns substantial winit/egui/wgpu event-loop, window, GPU, file-dialog, platform and settings integration. Large orchestration files such as the app host deserve further decomposition review. This is maintainability risk, not evidence that the program is poorly engineered.

**SculptCraft lesson:** make the domain command engine and document model independently hostable before building native or browser shells. UI, renderer, OS services and transport should be adapters, not hidden dependencies of the model.

### 3. A strong local agent-control pattern

OxyBrush has a thoughtful local-first MCP shape: opt-in, loopback binding, session token, stdio for headless operation, explicit CLI attach, shared undo history, change notifications, versioned geometry reads/writes and a documented tool catalogue. The in-app WASM plugin host adds panels, commands, progress and sandboxed execution.

This is the strongest fit with SculptCraft's automation direction. It demonstrates that an artist can keep control while an agent inspects and modifies the same scene.

The limitation is intentional but important for WebOS: OxyBrush's live desktop transport is local-only. Its Python SDK is a client to MCP, not proof of a transport-neutral public application API. The CLI batch subcommands are narrower than the full desktop capability set. The roadmap also identifies selection/cursor context, larger sparse writes and procedural brush/import/export extension points as future work. [Issue #721](https://github.com/crisprintsstuff/OxyBrush/issues/721) asks for custom alpha stamps in the headless CLI.

**SculptCraft lesson:** define one versioned command/capability schema and implement adapters for native GUI, headless CLI, MCP, Python SDK, TypeScript SDK and WebOS. They should share validation, permissions, undo/transactions, provenance and error semantics. Do not make MCP the internal application API.

### 4. Versioned, capability-based plugins

The in-app WASM runtime has a manifest, API versions and explicit capabilities. This is a good baseline for sandboxing and compatibility. The .oxyaddon packaging idea is also useful.

For SculptCraft, extend this with signed publisher identity, permission previews, resource quotas, deterministic cancellation, dependency resolution, compatibility declarations and permission audit. Choose a runtime based on demonstrated needs rather than adopting a component model prematurely.

## Where OxyBrush does not meet the SculptCraft direction

### 1. WASM plugin support is not browser application support

OxyBrush uses wasmi to execute plugins inside its desktop process. Its release workflow builds native desktop artifacts; the app crate depends on native window/event, dialog, file-system and platform integration. A wgpu renderer and a WASM plugin runtime do not automatically make the entire app compile or behave correctly in a browser.

A real browser distribution needs a web host and browser service adapters: canvas/event integration, WebGPU capability detection, browser-compatible file import/export, IndexedDB/OPFS persistence, worker strategy, browser lifecycle/recovery, downloads, static assets and a complete release bundle. Any threaded WASM build must document and validate the cross-origin isolation headers and hosting requirements it needs. A standalone .wasm file is not a deployable application.

Issue #722 is therefore a real gap, not a solved feature.

### 2. Mobile/tablet friendliness is not a shipped platform

OxyBrush has useful groundwork: a Touch layout, on-screen modifier controls, long-press help, multi-touch navigation gestures, stylus/pressure event handling and tablet-specific platform work. Those ideas are worth studying.

But the current roadmap marks the iPad build and Apple Pencil polish as future work, and TestFlight distribution as blocked on maintainer account setup. Documentation still identifies some pen-pressure and real-device behavior as unverified; [Issue #720](https://github.com/crisprintsstuff/OxyBrush/issues/720) reports a pen pressure/size problem in Stamp mode. No Android mobile/tablet release is included in v5.0.1.

A larger touch layout in a desktop window is not the same as a mobile-first product. It does not prove safe-area handling, portrait/landscape adaptation, lifecycle suspend/resume, memory/thermal behavior, browser storage, keyboard avoidance, palm rejection or stylus/finger gesture arbitration on real hardware.

**SculptCraft lesson:** tablet is a first-class authoring target in interaction design, even if native Android/iPad packages are staged after browser feasibility. Phone can begin as a compact companion/light-editing mode; do not promise full dense-sculpt parity until hardware tests justify it.

### 3. SDF/CSG is not yet the complementary modeling system we want

OxyBrush has mesh booleans, voxel/VDB-related crates and remeshing workflows. Those are useful but are not a first-class nondestructive SDF/CSG document model.

SculptCraft's intended differentiator is a live editable composition graph: primitives, transforms, union/subtract/intersection, smooth blending, modifiers, procedural parameters, resolution policy, bounds, cached evaluation, ray-marched preview and controlled mesh extraction. The graph must survive save/load, undo, automation and interchange. [Issue #697](https://github.com/crisprintsstuff/OxyBrush/issues/697) is evidence that real-time SDF boolean/ray-marching functionality is still a requested direction there.

Build this as a first-class domain model in SculptCraft, not as a late plugin or thin wrapper around mesh booleans. Mesh and SDF need explicit conversion/fidelity contracts and connected workflows.

### 4. The API surface is promising but not yet a universal app contract

The MCP guide documents scene inspection, piece selection, brush configuration, strokes, masks, remesh/decimate/subdivide, undo/redo, camera changes, geometry reads/writes, viewport state/images and living-stroke actions. The CLI adds file conversion and batch operations.

However:
- Not every editor operation appears to have a stable public command counterpart.
- CLI commands are a smaller curated subset.
- Python communicates through MCP; it is not an independent core SDK.
- MCP is intentionally local-only, not a general remote/WebOS transport.
- Desktop-only viewport/stroke tools have headless limitations.
- There is no demonstrated TypeScript/WebOS SDK with generated schemas and compatibility tests.

This is not a criticism of local-only security. It is a reason not to make the local MCP listener the sole integration contract.

### 5. Broad sculpting does not mean complete DCC scope

OxyBrush is focused on sculpting and sculpt-adjacent workflows. Its roadmap still identifies incomplete UV authoring, some retopology/instance work, texture workflows and further rendering. That is a reasonable scope choice.

Do not treat its extensive feature list as proof every professional 3D workflow is complete. SculptCraft should also avoid feature-parity sprawl. Complete the core sculpt + live SDF composition loop, document/persistence, interchange and agent workflow before expanding into animation, rigging or general-purpose DCC scope.

## Mobile/tablet requirements to carry into SculptCraft

1. **Responsive workspace:** desktop, tablet landscape, tablet portrait and narrow-phone layouts. The viewport remains dominant; inspectors/tool shelves become drawers, contextual panels or compact rails.
2. **Touch-first controls:** large targets, clear active state, one-handed quick controls, no hover-only functions, long-press help and reachable undo/redo.
3. **Input arbitration:** stylus draws/sculpts; finger gestures navigate or manipulate UI under explicit configurable rules. Define palm rejection and accidental-contact suppression. Preserve pressure, tilt, azimuth, twist, eraser and side buttons where hardware exposes them.
4. **Gesture grammar:** discoverable orbit/pan/zoom, frame, undo/redo, selection, brush-size/strength adjustment and menu access; avoid OS gesture conflicts.
5. **Orientation/lifecycle:** safe areas, dynamic text/UI scaling, keyboard avoidance, rotation, suspend/resume, low-memory warnings, autosave/recovery and interrupted GPU work.
6. **Real-device acceptance:** qualify at least one Android tablet + active stylus and one iPad + Apple Pencil before claiming general tablet support. Add phone touch-only tests for compact mode. Emulator success is not sufficient for pressure, palm rejection, latency or thermals.
7. **Performance profiles:** desktop high fidelity, tablet balanced and phone/low-memory preview. Explain preview quality changes; never silently reduce saved model fidelity.

Full professional sculpting parity on phones should be a separately validated decision. A responsive browser shell and agent/scene companion mode can deliver value earlier.

## SDK, CLI, API and MCP architecture recommended for SculptCraft

Use one internal **typed command and capability layer** as the contract. Each command defines a stable operation ID/schema, typed inputs and validation, resource limits, structured errors, permissions, transaction/undo scope, document revision preconditions, progress/cancellation and provenance.

Provide adapters:

| Surface | Role |
|---|---|
| Rust API/crates | Native app and trusted extensions |
| CLI | Deterministic scripts, batch jobs, build farms and CI |
| MCP | Tool discovery and agent interaction; local stdio/loopback for desktop, WebOS bridge for browser embedding |
| Python SDK | Procedural workflows, notebooks, DCC interop and automation |
| TypeScript SDK | Browser/WebOS integration and app embedding |
| WASM plugins | Sandboxed in-process tools/panels with capability grants |
| Optional REST/WebSocket service | Explicit remote sessions; never required for local authoring |

Generate or validate OpenAPI/JSON Schema/MCP descriptions and SDK bindings from the same command definitions. Add cross-surface conformance tests so an operation has consistent validation, undo, permissions and results via GUI, CLI, MCP, Python and TypeScript. A browser app should expose a MessagePort/postMessage integration adapter to the WebOS shell rather than require a browser page to connect to a desktop loopback socket.

## Landing page audit: keep the visual direction, shorten the content

The OxyBrush landing page is a useful reference for SculptCraft: immediate product identity, strong hero, clear download CTA, release highlights, feature cards, visual hierarchy, architecture section and links to deeper resources. The dark visual language and concise feature cards are worth studying.

It is too long for a first-visit product page. The full historical changelog is rendered inline down through early versions; move that to a separate releases/history page. The main navigation also has many in-page destinations. On narrow screens, the primary desktop nav is hidden at the large breakpoint and the reviewed header does not provide an equivalent compact navigation menu.

There are content freshness mismatches:
- Latest GitHub release is v5.0.1, while the static page's fallback content says v5.0.0. Its JavaScript attempts to query GitHub releases and update the version dynamically, so the static fallback is the reliability problem.
- The page counts 19 brushes in one section and says 17 dedicated tools in the hero, while the current README reports 21 sculpting brushes.
- Inline release history increases page length and competes with the first-use message.

Recommended SculptCraft landing-page structure:
1. Hero: one-sentence value proposition, prominent **Try in browser** (only when WASM ships), **Download desktop** and GitHub links.
2. Product media: one short capture or curated screenshot gallery showing real UI/core workflow.
3. Four or five capability cards: mesh sculpting, live SDF/CSG, artist-first tablet UX, automation/SDK/MCP, native + web distribution.
4. Compact diagram showing the shared command core across GUI, CLI, SDK and MCP.
5. Platform matrix: verified desktop/mobile/browser support with limitations labelled.
6. Latest release summary with three highlights and link to full releases.
7. Community/contribution/security/footer links.

Move architecture internals, every tool parameter, long changelogs, full feature matrices and tutorials to documentation. Make mobile navigation explicit, keep tap targets comfortable, lazy-load media, respect reduced-motion preferences, and ensure the site remains legible if CDN/API requests fail. Compile CSS at build time instead of depending on the Tailwind browser CDN; self-host essential assets where practical. Dynamic version lookup should be progressive enhancement, not the only source of release truth.

## Reuse as reference vs. do not adopt blindly

**Reuse as reference**
- Brush/stroke/mask/multires user workflows and tests.
- Project/mesh attribute and undo patterns, subject to independent review.
- Rust crate separation for mesh, sculpt, history, topology, IO, renderer and document.
- Local-first MCP security, token rotation and stdio/headless workflow.
- Explicit plugin capabilities, API version negotiation and in-app WASM runtime.
- Release packaging and per-platform CI ideas.
- Touch layout concepts and long-press discoverability.

**Do not adopt blindly**
- Desktop-first host/event-loop design as shared app architecture.
- MCP as the sole internal API or automatic WebOS remote transport.
- Desktop Touch layout as evidence tablet/mobile support is finished.
- In-app WASM plugins as evidence of a browser app build.
- Mesh booleans/VDB/remesh as a substitute for persistent SDF/CSG.
- Every roadmap feature; retain SculptCraft's tighter product thesis.

## Recommended next steps

1. Create an OxyBrush compatibility spike around one vertical slice: load document → inspect scene → run a typed sculpt/mesh operation → undo → save/export. Map behavior/data model into SculptCraft's command layer.
2. Prototype that command across native GUI, CLI, MCP, Python and TypeScript/WebOS adapters. Reject designs that duplicate validation or transaction logic.
3. Build a browser/tablet feasibility spike early: shared Rust geometry core + responsive browser shell + WebGPU canvas + IndexedDB/OPFS save/load + touch/stylus input. Publish a deployable static preview.
4. Prototype a procedural SDF/CSG composition tree with live ray-marched preview and deterministic mesh extraction. This is a core differentiator.
5. Run a hands-on OxyBrush usability trial on desktop and a real stylus tablet before deciding whether upstream code reuse is worth the coupling cost.

**Final verdict:** OxyBrush is polished enough to learn from and belongs in the reference set. It is not, as currently released, a ready-made WebOS app, universal automation platform or complete SculptCraft substitute. Borrow workflows and engineering patterns selectively; keep SculptCraft's browser, tablet, SDF/CSG and unified command-contract requirements explicit from the start.

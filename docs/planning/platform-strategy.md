# Platform Strategy

SculptCraft is designed for multiple form factors from the beginning. Desktop is the high-performance reference, but tablet is a first-class creative target—not a late responsive cleanup. Browser delivery is an official application distribution target, not merely a marketing demo.

## Experience tiers

1. **Desktop studio:** full authoring, dense meshes, complete panels, keyboard/mouse and pen-tablet workflows.
2. **Tablet studio:** first-class sculpting and SDF composition with active stylus + touch, adaptive panels, gesture navigation and a viewport-dominant interface. Support landscape and portrait; do not assume a keyboard is attached.
3. **Browser/WebOS:** client-rendered WebAssembly application with local project storage, browser file import/export, and an embedding API for the host shell.
4. **Phone companion:** responsive inspection, review, annotation, light editing, agent/task control and quick operations. Full high-density sculpting parity on phones is not a release assumption; validate it on actual devices before committing.
5. **Native mobile packages:** Android tablet first after input/GPU/memory/lifecycle proof; iPad/iOS according to framework and distribution feasibility. The shared tablet UX must not depend on one vendor's stylus API.
6. **ARM/edge:** support ARM where useful; phones/tablets may review, control or provide bounded jobs. Do not assume microcontrollers can sculpt dense geometry.

## Shared interaction contract

Normalize mouse, keyboard, touch, stylus, trackpad and future 3D input through an input adapter. Preserve device type/ID, timestamps, pressure, tilt, azimuth, twist, eraser and side-button state where available. UI and domain commands must not infer "mouse" from pointer semantics.

Define and test explicit input arbitration:
- Active stylus contact is the primary draw/sculpt source.
- Finger contact on an active-stylus device defaults to navigation/UI, not accidental sculpting; make the policy configurable.
- Multi-touch orbit/pan/zoom must not conflict with OS edge gestures.
- Palm rejection, stylus hover, pressure dropout and side-button behavior require device tests.
- Mouse/keyboard remain full-fidelity inputs on desktop; touch-only controls must provide functional equivalents to keyboard modifiers.

## Responsive UX requirements

- The viewport remains the dominant surface at every size.
- Desktop docks become contextual drawers/rails on tablet; tablet portrait and landscape get intentionally different layouts.
- Tool settings are contextual and collapsible; avoid shrinking the viewport to preserve every desktop panel.
- Provide a compact brush/tool shelf, reachable quick actions and always-visible undo/redo on touch layouts.
- All primary touch targets should be comfortably sized (target 44–48 CSS px where practical); no hover-only operation.
- Support long-press help, accessible names, visible focus, high contrast, UI scale and reduced motion.
- Respect safe areas, keyboard appearance, orientation changes and dynamic text scaling.
- Phone UI prioritizes a small set of high-confidence tasks. Hide advanced panels behind deliberate navigation rather than compressing desktop UI.

## Priority order

1. Keep the **domain command core, document model and geometry engines** host-independent.
2. Validate the native desktop vertical slice and a browser/tablet vertical slice against the same model/command API.
3. Add the official WebAssembly application build and static deployment path early enough to expose architecture mistakes before the UI/OS layer hardens.
4. Qualify Android tablets and stylus workflows; add native mobile packaging only when real-device results justify it.
5. Extend phone companion functions after tablet interaction is stable.
6. Expand ARM/edge compute through bounded, versioned and cancellable jobs.

The framework decision must pass a realistic desktop + browser + tablet prototype. A framework that only works well with a mouse on a desktop is not acceptable merely because its desktop demo looks polished.

## Browser architecture

Web delivery should be a static application shell + WebAssembly modules + assets, with no mandatory application server or account. A release bundle must include all required loader/runtime JS, WASM, HTML/CSS, workers, icons/assets, manifest/version metadata and license notices; a standalone WASM binary is not considered a browser release.

Browser adapters cover WebGPU capability selection/fallback, pointer/touch/stylus input, browser file picker and download flow, IndexedDB/OPFS persistence, lifecycle/recovery, and service-worker update safety. If threads or shared memory are used, document and validate the required cross-origin isolation headers and hosting policy. Provide a deterministic single-thread/limited-memory profile where feasible.

For embedding in WebOS, expose a versioned host bridge using MessagePort/postMessage (or an explicitly supported browser extension API), with origin validation, schema validation, scoped permissions and structured errors. Do not require a browser page to call a native loopback socket as its only integration path.

## Device qualification

Browser/mobile validation covers GPU feature support, memory ceilings, thermal throttling, sustained input latency, stylus pressure/tilt/hover, palm rejection, file import/export, autosave, suspend/resume, orientation, safe areas, keyboard interaction and recovery after tab/process eviction.

Minimum tablet acceptance before claiming support: one recent Android tablet with active stylus and one iPad with Apple Pencil, tested on physical devices. Add phone touch-only interaction tests for compact/companion mode. Emulator tests supplement but do not replace physical input and thermal tests.

Adaptive quality profiles may tune previews, brush evaluation, SDF preview resolution, GPU budgets and background concurrency. The UI must explain quality changes; saved project detail is never silently reduced.

## Edge and remote compute

Future edge workers may render, bake or analyze remotely, but jobs are versioned, cancellable and tied to a document revision. Remote results are returned as proposals/artifacts and never silently mutate the local project.

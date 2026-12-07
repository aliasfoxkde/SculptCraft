# Testing and Coverage

## Portfolio
- Unit: domain, math, validation and state transitions.
- Property: transforms, topology, SDF, remesh, serialization, history.
- Integration: command pipeline, lifecycle, geometry, renderer and adapters.
- Golden/regression: reference geometry, file round-trips, render snapshots, bug reproducers.
- Fuzz: importers, project parser, mesh/volume decoders, plugin manifests and command schema.
- Visual/UI: deterministic interaction and screenshot tests.
- Platform: GPU/driver/input/file-picker/lifecycle per OS/browser/device.
- Performance: reference scenes, brush latency, CSG, remesh, save/open/export/startup.

## Coverage target
>=99% line/region coverage across first-party testable core. Public APIs, critical algorithms, parsers, command validators, migrations and undo/redo need explicit boundaries. Exclusions are limited to generated or inherently environment-bound glue, with exact modules, reason, compensating tests, owner and removal condition. Never exclude difficult math/geometry to inflate a metric.

Coverage is not proof. Add mutation tests, property/fuzz, review, visual acceptance and benchmarks.

## Candidate tooling
cargo-nextest, cargo-llvm-cov, cargo-mutants, proptest, cargo-fuzz/libFuzzer, Criterion and UI automation selected after framework spike. Pin tool versions/config.

## Change-aware CI
Docs-only → docs links/config. UI-only → changed crate and interactions. Geometry → unit/property + direct dependents. Domain/serialization → dependent integration and migration/round-trip. Renderer → relevant backend/platform smoke. Milestone/release → full suite, coverage, security, packages and benchmarks. Skipped is never passed.

## Initial gates
>=99% core coverage; critical invariants/property tests; >=85% mutation score on selected critical logic with survivors triaged; no unowned ignored/failing tests; zero Clippy warnings; fuzz targets with limits/corpus.

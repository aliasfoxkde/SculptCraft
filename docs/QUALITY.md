# Quality Engineering

Quality is a release property. Every task includes tests, static analysis, security review and acceptance evidence.

- TDD for domain/geometry behavior.
- rustfmt and Clippy with warnings denied.
- Strong types, explicit invariants/errors; safe Rust by default.
- Unit, integration, property, fuzz, regression, contract, visual, accessibility, platform and performance tests as appropriate.
- Benchmark before optimize; profile before redesign.
- Periodic architecture reports/refactoring based on real friction.
- Locked/reproducible builds, SBOM, dependency/license audit and provenance.

## Coverage
Target **>=99% line/region coverage across first-party testable core logic**. Public contracts, parser validation, numeric edge cases, undo/redo and geometry invariants need explicit boundary tests. Generated/platform/GPU glue can have narrowly justified exclusions; never exclude algorithm-heavy code to inflate score. Coverage is not correctness proof: use property/fuzz/mutation tests and reviews.

## Change-aware CI
Docs-only → docs validation. UI-only → affected UI + interactions. Geometry → unit/property + affected dependents. Shared model/serialization → direct dependents + migration/round-trip. Renderer → applicable backend/platform tests. Milestone/release → full suite, coverage, security, packages and benchmarks. Do not rerun unrelated pipelines; skipped is not passed.

See [testing/coverage](quality/testing-and-coverage.md), [performance](quality/performance-targets.md), [rubric](quality/acceptance-rubric.md), [GitHub setup](releases/github-admin-setup.md).

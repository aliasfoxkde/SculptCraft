# Quality Engineering

Quality is continuously enforced by the agent workflow, not deferred to final cleanup.

## Engineering practices
- TDD for domain/geometry behavior; behavior tests cross the public module interface.
- rustfmt and Clippy with warnings denied.
- Strong domain types, explicit invariants/errors, safe Rust by default.
- Unit, integration, property, fuzz, regression, contract, visual, accessibility, platform and performance tests as appropriate.
- Benchmark before optimizing; profile before redesign.
- Independent review for consequential code and all feature sign-offs.
- Reproducible builds, locked dependencies, SBOM, license/security audit and provenance.

## Coverage and mutation
Target **>=99% line/region coverage for first-party testable core logic**. Public contracts, parser validation, numeric edge cases, undo/redo and critical geometry invariants need explicit boundary tests. Generated/platform/GPU glue may have narrow, justified exclusions; never exclude hard algorithm code to inflate percentages.

Use coverage alongside property testing, fuzzing, mutation testing, review, visual acceptance and performance evidence. Initial mutation target is >=85% on selected critical logic, with every surviving mutant triaged. No new ignored/failing tests without a tracked issue and owner.

## Independent feature acceptance
The implementer does not solely grade its own feature. A QA/verification agent reproduces realistic workflows, challenges boundary/error cases and checks evidence. An independent UX/artist review contributes to workflow scoring when available. Missing external user research is recorded honestly, not fabricated.

Every feature/GUI element must score >=9.0/10 weighted and >=9/10 in critical dimensions; no open critical/high defect. If it fails, create a repair task targeting the lowest evidence-backed dimension. After three unsuccessful solution iterations, change approach/reassign/decompose; do not lower the threshold.

## Change-aware verification
Run checks for changed files and affected dependency closure. Docs-only → docs links/config. UI → affected UI and interaction tests. Geometry → algorithm/property tests and direct dependants. Shared domain/serialization → dependants plus migrations/round-trip. Renderer → relevant backend/platform smoke. Affected Rust workspace packages should be selected from Cargo metadata and dependency edges when the workspace grows. Do not rerun unrelated GPU/mobile jobs.

Nightly/milestone/release sweeps run broader suites. A skipped job is not reported as passed. The CI workflow uses a change detector to avoid running unrelated docs/Rust scopes.

## Continuous audits
Every PR gets focused review. Nightly checks cover relevant tests/fuzz/coverage/security/performance. Milestones trigger architecture, accessibility, usability, threat-model and debt reviews. Releases trigger full platform/package/provenance validation. Details: [testing](quality/testing-and-coverage.md), [performance](quality/performance-targets.md), [rubric](quality/acceptance-rubric.md), [continuous improvement](agentic/continuous-improvement.md).

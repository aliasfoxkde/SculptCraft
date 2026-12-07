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

## Dynamic, change-aware CI

The CI workflow always starts with a lightweight path classifier and always reports one stable required-gate check. It does not use workflow-level path filters, because skipping a required workflow can leave its status pending.

| Changed scope | Checks to run |
|---|---|
| Markdown/docs only | Documentation existence, local-link and task-graph validation |
| .github workflow or CI helper | Python syntax and CI helper regression tests |
| Rust source, Cargo manifest/lockfile or Rust toolchain/config | Affected Cargo packages plus reverse dependants; workspace-wide changes select all packages |
| Multiple recognized scopes | The union of checks for those scopes |
| Unknown/unmapped files, empty/uncertain diff, or manual full run | Conservative full validation |

The documentation validator checks the repository's local documentation graph so a rename or deletion cannot leave an inbound link broken. This is a lightweight docs-only pass; it does not build Rust or run unrelated platform jobs. CI helper tests run only when automation changes. Rust checks run only when Rust/workspace inputs change or a conservative full run is requested.

The detector uses both sides of renames/deletions, compares first pushes against the default branch, and falls back to full validation when it cannot safely classify the diff. As new subsystems are added, add explicit path scopes and tests before adding expensive jobs. Keep one required required-gate status; conditional scope jobs can be skipped when irrelevant without leaving stale required checks pending.

Manual workflow dispatch defaults to full validation. Merge-queue builds use the merge_group event. Nightly, milestone and release pipelines should expand coverage beyond the per-PR delta, rather than making every small PR pay the full matrix cost.

## Independent verification
Run checks for changed files and affected dependency closure. UI changes run affected UI and interaction tests. Geometry changes run algorithm/property tests and direct dependants. Shared domain/serialization changes run dependants plus migrations/round-trip. Renderer changes run relevant backend/platform smoke tests. Affected Rust workspace packages are selected from Cargo metadata and dependency edges. Do not rerun unrelated GPU/mobile jobs.

A skipped job is not reported as passed; the stable gate checks that every applicable job succeeded. See [continuous improvement](agentic/continuous-improvement.md).

## Continuous audits
Every PR gets focused review. Nightly checks cover relevant tests/fuzz/coverage/security/performance. Milestones trigger architecture, accessibility, usability, threat-model and debt reviews. Releases trigger full platform/package/provenance validation. Details: [testing](quality/testing-and-coverage.md), [performance](quality/performance-targets.md), [rubric](quality/acceptance-rubric.md), [continuous improvement](agentic/continuous-improvement.md).

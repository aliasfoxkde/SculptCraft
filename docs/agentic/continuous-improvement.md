# Continuous Improvement and Hill-Climb Program

Improvement is an always-on workstream, not a final polish phase.

## Feature hill climb

For each feature:
1. Define a real artist/automation task and measurable outcome.
2. Capture baseline behavior, latency, memory, screenshots and known failures.
3. Have an independent QA agent challenge correctness and usability.
4. Score the feature using the rubric; identify its lowest evidence-backed dimension.
5. Fix the highest-impact bottleneck, add regression tests, and remeasure.
6. Repeat until the weighted score is >=9.0/10 and every critical dimension is >=9.
7. Record limitations and sign-off evidence. No author-only scoring.

If no real artist is available for a usability study, do not fabricate user evidence. Use task-based heuristic evaluation and internal workflow tests as provisional evidence, mark the user-validation gap, and keep the feature's adoption claim qualified.

## Architecture improvement

Run Matt Pocock's improve-codebase-architecture method or an equivalent independent architecture scan:
- before a large cross-module feature;
- after substantial code has accumulated;
- when change friction, duplicated logic, cyclic dependency or unclear boundaries appear;
- at each major milestone and on a recurring maintenance cadence.

The report must identify observed pain, candidate deepening/refactor, affected modules, expected payoff, migration/test plan and risk. Refactor only when it improves a concrete quality attribute. Keep the report in the repository and create tasks from actionable findings.

## Continuous audits

- **Every PR:** task scope, tests, security, docs, dependency/license and failure modes.
- **Nightly:** tests, fuzz budget, coverage trend, performance regression and dependency audit.
- **Milestone:** architecture report, UI scorecards, platform matrix, threat-model refresh and technical-debt review.
- **Release:** full test/coverage/security/license/performance/compatibility/package/provenance matrix.
- **Periodic:** accessibility, localization, extension ecosystem, documentation freshness, API compatibility and user-feedback review.

## Quality trend signals

Track coverage (not only aggregate percentage), mutation survivors, flaky tests, escaped defects, crash/recovery rate, startup and interaction latency, memory high-water mark, save/export integrity, build reproducibility, issue response, dependency freshness, plugin failures and feature score distribution.

Do not optimize a vanity metric. Each trend needs a threshold, owner, diagnostic path and remediation task.

## Improvement output

Every review produces one of: no action with rationale; a focused refactor task; a defect task; a new benchmark/test; an ADR supersession; or a roadmap reprioritization. Update memory and session history only when the change is materially durable.

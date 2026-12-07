# Phase 12 — Continuous Operations and Product Evolution

**This is a perpetual operating phase, not a final milestone that is completed once.** Start its lightweight controls as soon as the corresponding code/product surface exists. Increase cadence and automation as the user base grows.

## Operating work packages

### SC-1201 — Establish engineering health dashboards
- **Complexity:** M
- **Dependencies:** SC-0209
- **Agent profile:** DevOps/quality engineer
- **Deliverable:** Trend CI reliability, coverage, mutation, crashes, performance, memory and build/release health.
- **Acceptance:** Each metric has a definition, source, owner, threshold and actionable alert; telemetry is privacy-preserving.

### SC-1202 — Schedule recurring architecture audits
- **Complexity:** S
- **Dependencies:** SC-0201
- **Agent profile:** Architecture owner
- **Deliverable:** Run improve-codebase-architecture reports at agreed code-growth/milestone triggers.
- **Acceptance:** Reports are versioned; actionable findings become prioritized tasks; no report-only theater.

### SC-1203 — Automate dependency and license maintenance
- **Complexity:** M
- **Dependencies:** SC-0201, SC-0006
- **Agent profile:** Supply-chain engineer
- **Deliverable:** Monitor advisories, dependency drift, license changes, notices and SBOM deltas.
- **Acceptance:** Risk-based update PRs, reproducible checks, documented exceptions and rollback.

### SC-1204 — Operate privacy-aware feedback and triage
- **Complexity:** M
- **Dependencies:** SC-0009, SC-1005
- **Agent profile:** Product operations/QA
- **Deliverable:** Route issues, crash reports, feature requests, usability feedback and duplicate reports into task candidates.
- **Acceptance:** Consent, redaction, severity, reproducibility and retention policy enforced; no private project content collected by default.

### SC-1205 — Maintain security response and incident readiness
- **Complexity:** M
- **Dependencies:** SC-0006, SC-1007, SC-1108
- **Agent profile:** Security owner
- **Deliverable:** Operate vulnerability intake, dependency response, incident playbooks and recovery exercises.
- **Acceptance:** Response ownership, severity SLA, disclosure process, key rotation and release mitigation rehearsed.

### SC-1206 — Maintain project/API compatibility
- **Complexity:** M
- **Dependencies:** SC-0204, SC-0702, SC-0901
- **Agent profile:** Storage/API compatibility owner
- **Deliverable:** Maintain project migrations, SDK/MCP schemas and format regression fixtures.
- **Acceptance:** Supported-version matrix and automated forward/backward compatibility policy are tested and published.

### SC-1207 — Keep documentation and learning material current
- **Complexity:** M
- **Dependencies:** SC-0206, SC-0410, SC-1005
- **Agent profile:** Technical writer/education agent
- **Deliverable:** Maintain tutorials, sample projects, shortcuts, troubleshooting, API/plugin guides and release notes.
- **Acceptance:** Docs are versioned, tested against current UI/builds, accessible and discoverable.

### SC-1208 — Run continuous roadmap and product discovery
- **Complexity:** S
- **Dependencies:** SC-0102, SC-1204
- **Agent profile:** Product/research analyst
- **Deliverable:** Reprioritize features from actual user evidence, adoption friction, ecosystem changes and project strategy.
- **Acceptance:** Changes include evidence, opportunity cost, dependencies and scope decision; no silent roadmap drift.

### SC-1209 — Evaluate agent effectiveness and cost
- **Complexity:** M
- **Dependencies:** SC-0209, SC-0809
- **Agent profile:** Agent platform/QA engineer
- **Deliverable:** Measure agent task success, rework, review escapes, tool failures, context cost and model/provider capability.
- **Acceptance:** Benchmarks use representative SculptCraft tasks; routing improves outcomes without weakening verification or privacy.

### SC-1210 — Maintain community and contributor experience
- **Complexity:** M
- **Dependencies:** SC-0009, SC-1005
- **Agent profile:** Community/documentation owner
- **Deliverable:** Maintain discussions, triage rotations, contribution paths, roadmap visibility and release communications.
- **Acceptance:** Response expectations, moderation, escalation and contributor onboarding are documented and measured.

## Perpetual cadence

- Every change: focused tests, independent review, documentation and security consideration.
- Every night: applicable test/fuzz/performance/security suites and trend capture.
- Every milestone: architecture, usability, accessibility, platform and technical-debt review.
- Every release: complete release and compatibility evidence.
- Continuously: feedback triage, backlog reprioritization, agent/tool evaluation and regression repair.

Do not close Phase 12. Close individual tasks and continue its recurring operating loops.

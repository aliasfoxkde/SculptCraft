# Phase 00 — Inception and Governance

## Objective
Establish a trustworthy, navigable, reproducible baseline. Most repository files are prepared in this branch; operational GitHub settings and workflow verification remain.

## Exit gate
Human reviews/merges the baseline; docs CI passes; settings are configured or explicitly deferred.

## Atomic tasks

### SC-0001 — Review baseline and preserve license
- **Complexity:** XS
- **Dependencies:** none
- **Agent profile:** Repo steward
- **Deliverable:** Verify initial main tree and existing Apache-2.0 notice remain intact.
- **Acceptance:** Diff contains only intended additions and README replacement; LICENSE unchanged.
- **Status:** proposed

### SC-0002 — Validate root docs and navigation
- **Complexity:** S
- **Dependencies:** SC-0001
- **Agent profile:** Technical writer
- **Deliverable:** Check README/INSTRUCTIONS and all docs indexes/links.
- **Acceptance:** New contributor can locate vision, architecture, tasks, quality, release and session pages; no duplicate long-form docs.
- **Status:** proposed

### SC-0003 — Recheck research provenance and claims
- **Complexity:** M
- **Dependencies:** SC-0002
- **Agent profile:** Research analyst
- **Deliverable:** Recheck product status, source dates, licenses and technical claims.
- **Acceptance:** Time-sensitive facts have current sources/date; hypotheses labelled; clean-room distinction clear.
- **Status:** proposed

### SC-0004 — Review and merge planning baseline
- **Complexity:** S
- **Dependencies:** SC-0002, SC-0003
- **Agent profile:** Maintainer
- **Deliverable:** Review draft PR and merge after gates.
- **Acceptance:** Human-reviewed PR merged; no unresolved critical docs gap.
- **Status:** proposed

### SC-0005 — Configure main branch ruleset
- **Complexity:** XS
- **Dependencies:** SC-0004
- **Agent profile:** Repository admin
- **Deliverable:** Apply branch rules from admin checklist.
- **Acceptance:** Require PR and required-gate; block force-push/deletion; bypass documented.
- **Status:** proposed

### SC-0006 — Enable repository security features
- **Complexity:** XS
- **Dependencies:** SC-0004
- **Agent profile:** Repository admin
- **Deliverable:** Enable private vulnerability reporting, Dependabot and available secret scanning.
- **Acceptance:** Settings verified in GitHub; unavailable plan features recorded.
- **Status:** proposed

### SC-0007 — Configure Actions environments
- **Complexity:** S
- **Dependencies:** SC-0004
- **Agent profile:** Release engineer
- **Deliverable:** Create preview/staging/production environments and restrict refs.
- **Acceptance:** Production approval enabled where available; credentials scoped and not committed.
- **Status:** proposed

### SC-0008 — Verify first documentation CI run
- **Complexity:** XS
- **Dependencies:** SC-0004
- **Agent profile:** CI engineer
- **Deliverable:** Inspect docs-validation and required-gate results; fix failures.
- **Acceptance:** required-gate green; Rust job is skipped until Cargo workspace exists.
- **Status:** proposed

### SC-0009 — Create initial labels/milestones
- **Complexity:** S
- **Dependencies:** SC-0004
- **Agent profile:** Project steward
- **Deliverable:** Create area/priority/complexity/status labels and roadmap milestones.
- **Acceptance:** Triage taxonomy aligns with docs/TASKS.md; no duplicate labels.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

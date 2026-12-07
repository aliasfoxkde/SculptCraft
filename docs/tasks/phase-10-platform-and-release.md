# Phase 10 — Platform and Release Hardening

## Objective
Deliver signed reproducible artifacts and promote immutable builds through review/staging/production.

## Exit gate
Support matrix, release pipeline, provenance, install/update/rollback and public docs pass.

## Atomic tasks

### SC-1001 — Finalize platform matrix and MSRV
- **Complexity:** S
- **Dependencies:** SC-0201, SC-0210
- **Agent profile:** Platform architect
- **Deliverable:** Set OS/GPU/browser/Rust minimums from evidence.
- **Acceptance:** Each supported promise maps to actual CI/hardware coverage.
- **Status:** proposed

### SC-1002 — Build Windows installer pipeline
- **Complexity:** M
- **Dependencies:** SC-1001
- **Agent profile:** Release engineer
- **Deliverable:** Package native app/dependencies.
- **Acceptance:** Clean install/update/uninstall and signature verification.
- **Status:** proposed

### SC-1003 — Build Linux package matrix
- **Complexity:** M
- **Dependencies:** SC-1001
- **Agent profile:** Release engineer
- **Deliverable:** AppImage, DEB, Flatpak and assess RPM.
- **Acceptance:** Install/run/uninstall smoke tests and sandbox permissions.
- **Status:** proposed

### SC-1004 — Build macOS signing/notarization
- **Complexity:** M
- **Dependencies:** SC-1001
- **Agent profile:** Release engineer
- **Deliverable:** Package ARM64/x86_64 app and DMG.
- **Acceptance:** Signing/notarization/quarantine/update/install pass.
- **Status:** proposed

### SC-1005 — Harden Web/WASM deployment
- **Complexity:** M
- **Dependencies:** SC-0207
- **Agent profile:** Web platform engineer
- **Deliverable:** PR preview/staging, offline/update and production promotion.
- **Acceptance:** Browser matrix, cache safety, quota and human approval pass.
- **Status:** proposed

### SC-1006 — Evaluate Android APK
- **Complexity:** M
- **Dependencies:** SC-1001, SC-0207
- **Agent profile:** Mobile specialist
- **Deliverable:** Test touch/stylus/GPU/lifecycle and packaging viability.
- **Acceptance:** Go/no-go report; publish only if input/performance gates pass.
- **Status:** proposed

### SC-1007 — Add SBOM/provenance/artifact signatures
- **Complexity:** M
- **Dependencies:** SC-1002, SC-1003, SC-1004, SC-1005
- **Agent profile:** Supply-chain engineer
- **Deliverable:** Generate attestations/hashes/SBOM/signatures.
- **Acceptance:** Artifacts verifiable; secrets absent.
- **Status:** proposed

### SC-1008 — Implement immutable promotion/rollback
- **Complexity:** M
- **Dependencies:** SC-1005, SC-1007
- **Agent profile:** Release engineer
- **Deliverable:** Promote same digest after human approval and retain old release.
- **Acceptance:** Digest equality proven; rollback restores previous build.
- **Status:** proposed

### SC-1009 — Run release candidate gate
- **Complexity:** M
- **Dependencies:** SC-1002, SC-1003, SC-1004, SC-1005, SC-1007, SC-1008
- **Agent profile:** Release manager
- **Deliverable:** Run platform, coverage, security, perf, compatibility and scorecards.
- **Acceptance:** All P0/critical gates pass; known issues documented.
- **Status:** proposed


## Execution notes
Do not guess at unmet dependencies. Split work if scope grows beyond declared complexity. Give parallel agents disjoint file ownership. Attach exact commands, benchmark metadata, screenshots and test evidence. Update memory/session history at meaningful milestones.

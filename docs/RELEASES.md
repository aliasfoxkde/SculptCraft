# Releases and Delivery

## Artifact matrix
- Windows x86_64: signed MSI/EXE installer and portable ZIP.
- Linux x86_64: AppImage, DEB, Flatpak, source archive; RPM if demand justifies.
- macOS ARM64/x86_64: signed/notarized app bundle and DMG; universal if practical.
- **Web/WASM: official versioned application distribution**, not just a demo. Publish a complete web-dist.zip/deployable directory containing WASM, JS glue/loaders, HTML/CSS, workers, required assets, manifest/version metadata and license notices; deploy the same validated bundle to static hosting.
- Android: tablet-oriented APK/AAB after GPU/input/memory/lifecycle qualification.
- iPadOS: distribution target after native host, Apple Pencil and lifecycle validation.
- Source: immutable tag archive, checksums, SBOM and provenance.

## Agentic release flow
Agents build and validate artifacts autonomously. PR previews and staging deploys are automated. Release candidates are tested across platform/package matrices. The release agent assembles notes, migration guidance, hashes, SBOM, signatures and provenance. Production promotion uses the same immutable digest validated in staging.

A human approval remains required for stable public production publication unless the owner has explicitly granted a scoped standing authorization. This is an irreversible public action, not a routine phase gate. The agent must prepare everything and continue all other work while awaiting approval.

## Version/channel model
- Development builds identify source commit.
- Alpha/beta use SemVer prereleases after the relevant project-file and core workflow stability.
- Stable 1.0 follows committed first-release scope, compatibility policy, support and quality gates.
- Tags never move; release assets are immutable.
- Use staged rollouts/rollback where platform permits.

## Build and integration contract
Build once from a locked clean environment; test; generate checksums, SBOM and provenance; sign; upload to staging; smoke/install/update test; promote the same artifact after approval.

All delivery surfaces consume the same versioned domain command schema and project format. Native GUI, CLI, Rust API, MCP, Python SDK, TypeScript SDK, WASM plugins and browser WebOS host bridge must pass shared contract/conformance tests for validation, permissions, undo/transactions, revisions and structured errors.

A browser bundle is complete only when it starts from static hosting, passes supported-browser feature checks, imports/exports projects, persists/reopens local work, handles interrupted lifecycle, and can be embedded in the WebOS shell through a permissioned versioned message bridge. A compiled WASM file alone does not satisfy the release target.

Web builds should have a documented GPU compatibility matrix and a deterministic fallback profile where possible. If threaded/shared-memory WASM is used, validate COOP/COEP deployment headers and provide a hosting guide. Keep phone/tablet builds gated on real hardware performance, input fidelity, thermal and memory qualification.

## CI/CD and supply chain
Pin Actions by full SHA and dependencies by lockfile/tag/commit. Use least privilege and protected environments. Never put signing credentials, Apple credentials, Android keystores, cloud tokens or model-provider secrets in the repo. Per-PR CI is change-aware; nightly/milestone/release runs expand validation beyond the changed-file delta.

## Detailed references
- [Release engineering](releases/release-engineering.md)
- [Environment promotion](releases/environment-promotion.md)
- [GitHub admin](releases/github-admin-setup.md)
- [Platform strategy](planning/platform-strategy.md)

# Releases and Delivery

## Artifact matrix
- Windows x86_64: signed MSI/EXE installer and portable ZIP.
- Linux x86_64: AppImage, DEB, Flatpak, source archive; RPM if demand justifies.
- macOS ARM64/x86_64: signed/notarized app bundle and DMG; universal if practical.
- Web/WASM: CSR-first static app on Cloudflare Pages; GitHub Pages fallback.
- Android: experimental APK only after GPU/input/memory/lifecycle qualification.
- Source: immutable tag archive, checksums, SBOM and provenance.

## Agentic release flow
Agents build and validate artifacts autonomously. PR preview and staging deploys are automated. Release candidates are tested across platform/package matrices. The release agent assembles notes, migration guidance, hashes, SBOM, signatures and provenance. Production promotion uses the same immutable digest validated in staging.

A human approval remains required for stable public production publication unless the owner has explicitly granted a scoped standing authorization. This is an irreversible public action, not a routine phase gate. The agent must prepare everything and continue all other work while awaiting approval.

## Version/channel model
- Development builds identify source commit.
- Alpha/beta use SemVer prereleases after the relevant project-file and core workflow stability.
- Stable 1.0 follows committed first-release scope, compatibility policy, support and quality gates.
- Tags never move; release assets are immutable.
- Use staged rollouts/rollback where platform permits.

## CI/CD and supply chain
Build once from a locked clean environment; test; generate checksums, SBOM and provenance; sign; upload to staging; smoke/install/update test; promote the same artifact after approval. Pin Actions by full SHA and dependencies by lockfile/tag/commit. Use least privilege and protected environments. Never put signing credentials, Apple credentials, Android keystores, cloud tokens or model-provider secrets in the repo.

## Detailed references
- [Release engineering](releases/release-engineering.md)
- [Environment promotion](releases/environment-promotion.md)
- [GitHub admin](releases/github-admin-setup.md)

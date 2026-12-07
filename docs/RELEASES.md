# Releases and Delivery

## Target artifacts
- Windows x86_64: signed MSI/EXE installer and portable ZIP.
- Linux x86_64: AppImage, DEB, Flatpak and source; RPM if demand justifies.
- macOS ARM64/x86_64: signed/notarized app bundle and DMG; universal if practical.
- Web/WASM: CSR-first static app on Cloudflare Pages; GitHub Pages fallback.
- Android: experimental APK only after input/GPU/memory/lifecycle feasibility.
- Source: tag archive, checksums, SBOM and build provenance.

## Principles
SemVer after public API/project-file contracts exist; CI/nightly, alpha, beta, stable channels; immutable tags; build/attest once, promote same artifact; sign packages where required; publish hashes/SBOM/provenance/notices. Keep signing keys, Apple credentials, Android keystore and Cloudflare tokens out of source. Release notes state compatibility, migration, checks and known issues.

## Gates
Pre-alpha: clean build, vertical slice and tests. Alpha: useful sculpt loop, experimental format clearly labelled. Beta: migrations, feature inventory, security/performance gates. 1.0: P0 features >=9, supported platforms, recovery, signing and support process.
See [release engineering](releases/release-engineering.md), [environment promotion](releases/environment-promotion.md), [GitHub admin](releases/github-admin-setup.md).

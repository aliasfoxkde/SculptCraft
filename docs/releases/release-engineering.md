# Release Engineering

| Target | Candidate artifacts | Sign-off |
|---|---|---|
| Windows x86_64 | MSI/EXE installer, portable ZIP | Authenticode, clean install/update/uninstall |
| Linux x86_64 | AppImage, DEB, Flatpak, source tarball | Runtime deps, desktop integration, sandbox |
| macOS ARM64/x86_64 | Signed app bundle/DMG; universal if practical | Developer ID, notarization, hardened runtime |
| Web/WASM | Static CSR bundle + WASM/assets | Browser matrix, offline/update, memory/download |
| Android | Experimental APK | Stylus/touch/lifecycle/storage/ABI/memory |
| Source | Tagged archive, checksums, SBOM | Locked dependencies, reproducibility and notices |

Android is a feasibility gate, not a promise. iOS is future scope.

Use development commit builds, SemVer prerelease alpha/beta, then stable. Tags never move. 1.0 follows P0 acceptance, project compatibility contract and support process.

Pipeline: validate signed tag → tests/coverage/security/license/perf → reproducible platform builds → hashes/SBOM/provenance → signing → staging smoke/install/update → human approval → promote same immutable digest → notes/rollback instructions.

Commit Cargo.lock; build locked; pin Git dependencies and Actions by full SHA; use least privilege; preserve symbols securely; keep signing secrets in protected environments.

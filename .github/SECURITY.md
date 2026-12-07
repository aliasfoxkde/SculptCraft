# Security Policy

## Supported versions
There are no released application versions. Until releases begin, report vulnerabilities affecting this repository, workflows or implementation privately.

## Reporting
Do not open public issues for exploitable vulnerabilities, credential leaks, private project files or undisclosed security defects. Use GitHub private vulnerability reporting/Security Advisories if enabled; otherwise contact the owner privately through GitHub. Include affected commit/version, environment, impact, reproduction and mitigation. Allow time to investigate before disclosure.

## Priorities
- Treat projects, imports, textures, plugins, AI output and network assets as untrusted.
- Sandbox untrusted extensions in capability-restricted WASM by default.
- Keep API keys/signing material out of source and logs.
- Scope CLI/MCP filesystem access to approved project roots.
- Bound mesh/volume sizes, arithmetic, decompression, recursion, allocations and GPU resources.
- Sign release artifacts and publish checksums, SBOM and provenance.
- Maintain dependency auditing and incident response.

Private reporting, branch rules, secret scanning and Actions environments require owner configuration; see [GitHub admin setup](../docs/releases/github-admin-setup.md).

# Threat Model

## Assets
User projects, geometry, textures, brushes and file paths; document/undo integrity; plugin runtime; MCP/CLI sessions; AI credentials/prompts; release keys/artifacts/update channel.

## Threat sources
Malformed files, decompression bombs, malicious plugins, prompt injection embedded in project metadata, compromised AI output, overprivileged MCP clients, supply-chain attacks, GPU faults/resource exhaustion, interrupted saves and corrupt journals.

| Risk | Mitigation |
|---|---|
| Parser exhaustion | Size limits, checked arithmetic, bounded decompression, fuzzing |
| Invalid geometry destabilizes GPU | Validate indices/finite values/bounds/budgets before upload |
| Agent accesses outside workspace | Capability-scoped commands and approved project roots |
| Destructive agent edit | Preview, approval, revision check, transaction and undo |
| Plugin exfiltration | WASM sandbox, no ambient FS/network, grants/quotas |
| Secret leak | OS secret store, masked logs, never write to project |
| Prompt injection in assets | Treat content as data, never auto-execute |
| Supply-chain compromise | Locked deps, SHA-pinned Actions, SBOM, attestation, signatures |
| Project corruption | Atomic save, journal/checkpoints, recovery |

Security review is mandatory before network MCP, remote compute, marketplace, model downloads, sharing or updater.

# Security and Trust Architecture

Trust boundaries: project workspace; import parsers; GPU/driver; AI provider/output; MCP transport/client; plugin runtime/registry; update pipeline; optional cloud/remote worker.

Requirements: bounded parsing/decompression/recursion/allocation; geometry validation before GPU upload; filesystem only through approved project roots; opt-in networking; secrets outside project/logs; WASM sandbox and host-mediated commands; AI/MCP typed permissions/preview/approval/audit/undo; least-privilege CI, SHA-pinned Actions and signed attestations; fuzz parsers/geometry boundaries; crash/corrupt-journal/interrupted-save recovery. See [threat model](../security/threat-model.md).

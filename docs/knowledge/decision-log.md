# Decision Log

Statuses: proposed, accepted, rejected, superseded. Accepted decisions that materially constrain architecture should get a focused record under [docs/adr](../adr/README.md). Keep glossary definitions separate from implementation decisions.

| ID | Decision | Status | Rationale | Revisit trigger |
|---|---|---|---|---|
| ADR-0001 | Rust-first domain/application logic | Proposed | Product requirement and shared cross-platform core | Concrete subsystem cannot meet requirements |
| ADR-0002 | Strict clean-room by default | Accepted | Preserve independent implementation and provenance | Explicit human approval of licensed reuse |
| ADR-0003 | Mesh and SDF first-class | Accepted | Complementary polygon/implicit workflows | Evidence shows simpler model meets use cases |
| ADR-0004 | One typed command/transaction path | Accepted | Consistent undo, validation and agent parity | Measured boundary flaw |
| ADR-0005 | Evaluate wgpu + egui/eframe first | Proposed | Candidate stack, requires realistic prototype | Viewport/input/accessibility spike fails |
| ADR-0006 | WASM sandbox over stable Rust ABI for plugins | Proposed | ABI instability and capability isolation | Proven use case requires trusted native plugins |
| ADR-0007 | CSR-first WASM delivery | Accepted | Fast evaluation and shared core | Browser limitations block core workflow |
| ADR-0008 | 99% testable-core coverage objective | Accepted | Explicit quality target, complemented by mutation/property/fuzz | Metric proves misleading for a defined test class |
| ADR-0009 | Continuously agentic roadmap execution | Accepted | Agents plan, decide, implement, verify and continue across the whole roadmap | User changes operating model |
| ADR-0010 | Phase gates are local evidence gates, not human approvals | Accepted | Failed gates block only dependants; other lanes continue | Safety/legal boundary requires intervention |
| ADR-0011 | Work packages decompose into XS/S leaves before constrained-agent dispatch | Accepted | Prevents broad tasks being mislabelled atomic | Evidence justifies a different size |
| ADR-0012 | Change-aware CI and dependency-aware verification | Accepted | Avoid unrelated test/deploy reruns | Change detection misses real dependency impact |
| ADR-0013 | CLI/MCP smoke paths begin with shared command core | Accepted | Agent interfaces must be architectural, not late add-ons | Command model proves unsuitable for an adapter |

The initial ADRs 0001–0008 retain their statuses from the planning baseline except where explicitly updated. Provisional technology choices require prototypes, benchmarks and revisit triggers.

# Decision Log

Statuses: proposed, accepted, rejected, superseded. Accepted choices receive ADR with context, alternatives, evidence, owner and revisit trigger.

| ID | Decision | Status | Rationale | Revisit trigger |
|---|---|---|---|---|
| ADR-0001 | Rust-first domain/application | Proposed | Product requirement and shared cross-platform core | Concrete subsystem cannot meet requirements |
| ADR-0002 | Strict clean-room by default | Proposed | Preserve independent implementation claim | Explicit reuse decision |
| ADR-0003 | Mesh and SDF first-class | Proposed | Complementary polygon/implicit workflows | Prototype shows simpler model sufficient |
| ADR-0004 | One typed command/transaction path | Proposed | Consistent undo, validation and agent parity | Measured boundary flaw |
| ADR-0005 | Evaluate wgpu + egui/eframe first | Proposed | Rust native/web candidates | Viewport/input/accessibility spike fails |
| ADR-0006 | WASM sandbox over stable Rust ABI | Proposed | ABI instability, capability isolation | Proven native plugin use case |
| ADR-0007 | CSR-first WASM delivery | Proposed | Fast evaluation and shared core | Browser limits block useful workflow |
| ADR-0008 | 99% testable core coverage objective | Proposed | Quality target, complemented by mutation/property/fuzz | Metric proven misleading for specific class |

Do not accept proposals without alternatives, evidence, operating cost and a revisit condition.

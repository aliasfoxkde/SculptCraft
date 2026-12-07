# Agent Roles and Routing

Roles describe responsibilities, not mandatory one-agent-per-role staffing. One capable agent may cover several compatible roles; independent review must still be performed by a different execution context/agent for consequential work.

| Role | Owns | Typical assignment |
|---|---|---|
| Program orchestrator | Backlog, scheduling, dependencies, state, integration | Select ready work, dispatch, resolve blockers, keep roadmap moving |
| Principal architect | Domain boundaries, architecture, ADR quality | Shared contracts, persistence, concurrency, major refactors |
| Product/research analyst | User workflows, competitor evidence, prioritization | Feature definitions, usability research, scope decisions |
| Domain modeler | Ubiquitous language, invariants, aggregates | Document/scene/geometry/command model |
| Rust application engineer | Core services, commands, storage adapters | Typed operations, transactions, document lifecycle |
| Geometry specialist | Mesh topology and algorithms | Mesh editing, BVH, remesh, retopo, numerical robustness |
| Volume/SDF specialist | Implicit geometry and CSG | Sparse fields, Boolean composition, extraction/conversion |
| GPU/rendering specialist | wgpu/render pipelines and profiling | Viewport, overlays, compute, device lifecycle |
| UI/interaction specialist | Desktop/web UI, inputs and workflows | Panels, docking, stylus/touch, keyboard, accessibility |
| AI/automation specialist | AI provider contract, recipes, operation proposals | Safe AI workflow, CLI, MCP and agent interoperability |
| Security specialist | Threat model, permissions, sandbox and supply chain | Parsers, plugin isolation, secrets, MCP boundaries |
| QA/verification agent | Independent tests and acceptance evidence | Reproduction, adversarial tests, regression, scorecards |
| Performance engineer | Baselines, profiling and regression budgets | Brush latency, memory, renderer, storage and workload tests |
| Documentation/release engineer | User docs, changelog, packaging, provenance | Docs, installer workflows, SBOM, release notes |
| Integrator/reviewer | Cross-branch review and merge readiness | API compatibility, conflicts, impacted CI and evidence |

## Routing rules

- XS/S documentation/configuration/fixture tasks can go to generalist or lower-capability agents when paths and acceptance are explicit.
- M work packages must be decomposed into XS/S leaf tasks before assignment to a constrained agent.
- Geometry, persistence, GPU, concurrency, security and release tasks require a specialist or an architect-supervised implementation.
- Never use the implementer as the only reviewer of a critical feature.
- Do not give an agent a broad mandate such as "implement sculpting." Give it one observable behavior and one bounded interface.
- Use a separate test/QA agent to challenge claims and attempt to break the implementation.

## Capability-aware delegation

For a less capable model, specify the exact file boundary, API signatures or interface, expected inputs/outputs, test names, constraints, and a small checklist. Do not ask it to select architecture or infer broad context. For a stronger model, delegate exploration and decomposition, but require a written decision and measured evidence before production changes.

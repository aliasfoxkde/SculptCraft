# Roadmap

SculptCraft is delivered through autonomous, dependency-driven workstreams. The table gives maturity phases; it is **not a rule to finish every task in one phase before starting the next**. Agents continuously execute all ready work and advance automatically when local evidence gates pass.

## Product phases

| Phase | Outcome | Evidence gate |
|---|---|---|
| 00 — Inception/governance | Product baseline, policies, task graph and agent control plane | Repository governance and documentation CI are operational |
| 01 — Architecture/feasibility | Domain contracts, benchmarks and evidence-backed ADRs | Critical technical risks are resolved or safely isolated behind provisional interfaces |
| 02 — Application skeleton | Rust core, document lifecycle, native/web viewport, command/undo, CLI/MCP smoke paths | Native and browser vertical slice creates, renders, mutates, undoes, saves and reopens |
| 03 — Mesh/viewport | Mesh data, camera, picking, primitives, import and spatial queries | Reference mesh workflows are correct and benchmarked |
| 04 — Sculpting core | Stroke/input, brushes, pressure, symmetry, masks and history | Representative sculpt task passes independent feature rubric |
| 05 — SDF/CSG | Sparse volumes, composition, preview, extraction and conversion | Volume workflow and mesh conversion meet fidelity/resource contracts |
| 06 — Artist workflow/UI | Layers, multires, dynamic topology, materials, UX/accessibility | In-scope P0/P1 controls pass 9/10 with evidence |
| 07 — Interoperability/production | Formats, validation, retopo, bake, fabrication workflows | Assets round-trip with explicit compatibility and no silent loss |
| 08 — Agent platform | CLI/MCP parity, AI providers, proposals, approvals and audit | Human and agent clients share the same validated operation layer |
| 09 — SDK/extensions | Versioned SDK, sandbox, plugin manager and extension governance | Sample plugin passes conformance, security and lifecycle tests |
| 10 — Platform/release | Desktop, web and mobile qualification; packaging, signing and promotion | Release candidate meets platform, supply-chain and quality gates |
| 11 — Scale/device ecosystem | Peripherals, scanners, edge compute, collaboration, extension/asset ecosystem and spatial UX | Each capability earns a separate feasibility/product gate; no blanket commitment |
| 12 — Continuous operations/evolution | Security, compatibility, feedback, architecture and agent-quality loops | Perpetual operating controls run with measurable ownership and cadence |

## Milestones

- **M0 Governance baseline:** branch, documentation, agentic control plane and CI are reviewed and operational.
- **M1 Architecture confidence:** domain and technical choices have evidence-backed ADRs; reversible choices may be provisional.
- **M2 First vertical slice:** native + browser render, typed edit, undo/redo, save/reopen; CLI/MCP inspection smoke path.
- **M3 Sculpting MVP:** useful brush workflow with pressure, symmetry, masks, history and export.
- **M4 Hybrid geometry:** mesh/SDF workflows exchange data with explicit error reporting.
- **M5 Agent parity:** CLI and MCP can inspect and execute approved operations through shared commands.
- **M6 Public beta readiness:** supported platform artifacts, migration policy, security and support procedures.
- **M7 Stable 1.0:** committed first-release scope passes feature and release gates.
- **M8 Ecosystem/scale releases:** independently qualified device, edge, collaboration and extension capabilities.
- **M9 Sustainable operations:** recurring maintenance, quality and product-discovery loops are active.

## Parallel workstreams

Mesh and SDF can proceed concurrently once their shared document/renderer contracts exist. Format research starts during architecture; exporters follow their geometry APIs. CLI/MCP smoke integration starts with the command core, not after all sculpting. CI/security and benchmark work begin with the first code. UX, docs and accessibility evolve beside each feature. Packaging/deployment prototypes start as soon as each target emits a usable artifact.

See [dependency and parallelism model](agentic/dependency-and-parallelism.md).

## Autonomous progression

A gate is an evidence check. Passing it automatically unblocks downstream tasks. Failing it creates remediation work and blocks only affected dependants. Human approval is not required for routine phase progression, reversible ADRs, internal refactoring, draft PRs or staging builds. Escalate only under the [decision policy](agentic/decision-policy.md).

## Scope and future direction

Phase 11 contains opt-in expansion: hardware/device integrations, secure remote workers, collaboration, immersive workflows and ecosystem operations. Phase 12 is perpetual. Advanced UV, rigging, animation, simulation, full DCC rendering, marketplace commerce and cloud services are not silently included; agents must produce separate user-value, cost, risk and interoperability recommendations before adding them to committed scope.

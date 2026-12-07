# SculptCraft

**An experimental, open-source, clean-room digital sculpting and 3D creation application, built in Rust.**

[![CI](https://github.com/aliasfoxkde/SculptCraft/actions/workflows/ci.yml/badge.svg)](https://github.com/aliasfoxkde/SculptCraft/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Status: planning](https://img.shields.io/badge/status-planning-orange.svg)](docs/ROADMAP.md)

**Tags:** 3D sculpting · Rust · wgpu · WebAssembly · SDF · voxel · mesh · AI · CLI · MCP · SDK · plugins

> [!WARNING]
> SculptCraft is at the planning/bootstrap stage. No runnable application, verified sculpting feature, downloadable build, or production demo exists yet.

## Project

SculptCraft aims to make digital sculpting open, portable, automatable, extensible, and agent-native. The goal is a coherent sculpting system with a deterministic document model, high-performance geometry engines, an artist-first interface, and one capability layer shared by GUI, CLI, SDK, MCP server and plugins.

## Preview

Screenshots and live demo are pending the first verified vertical slice. The fastest planned evaluation path is a browser-based, client-rendered WebAssembly build; see [release strategy](docs/RELEASES.md).

## Start here

1. Read [INSTRUCTIONS.md](INSTRUCTIONS.md) before assigning agent work.
2. Review [agentic execution](docs/AGENTIC.md) to understand how agents continuously execute the roadmap.
3. Review [planning](docs/PLANNING.md), [roadmap](docs/ROADMAP.md), and [tasks](docs/TASKS.md).
4. Review [research](docs/RESEARCH.md) before changing technology, licensing or product decisions.

## Documentation navigation

| Reference | Description |
|---|---|
| [Agentic execution](docs/AGENTIC.md) | Multi-agent operating model, autonomy, task lifecycle and continuous execution |
| [Architecture](docs/ARCHITECTURE.md) | System boundaries and candidate Rust workspace |
| [Changelog](docs/CHANGELOG.md) | User-visible and project changes |
| [Features](docs/FEATURES.md) | Capabilities and master GUI/control inventory |
| [Knowledge](docs/KNOWLEDGE.md) | Glossary and decision log |
| [Memory](docs/MEMORY.md) | Durable project state |
| [Planning](docs/PLANNING.md) | Product vision and strategic sequence |
| [Quality](docs/QUALITY.md) | TDD, coverage, audits and independent sign-off |
| [Research](docs/RESEARCH.md) | Competitors, SculptGL, MagicaCSG, technologies and skills |
| [Releases](docs/RELEASES.md) | Artifacts, CI/CD, staging and signing |
| [Roadmap](docs/ROADMAP.md) | Full product roadmap and parallel workstreams |
| [Sessions](docs/SESSIONS.md) | Historical session index |
| [Tasks](docs/TASKS.md) | Work-package catalogue and execution decomposition |

## Community and project policies

- [Contributing](.github/CONTRIBUTING.md)
- [Code of Conduct](.github/CODE_OF_CONDUCT.md)
- [Security Policy](.github/SECURITY.md)

## Quick start

There is no application build yet. To review the planning baseline:

```bash
git clone https://github.com/aliasfoxkde/SculptCraft.git
cd SculptCraft
```

The implementation agent should begin from the actual repository state and execute the ready work continuously. It must not stop at Phase 01 waiting for a new instruction.

## Product principles

- **Rust-first core:** domain logic, geometry, commands, automation and application behavior in Rust.
- **Hybrid geometry:** polygon meshes and signed-distance-field volumes are first-class.
- **One capability surface:** GUI, CLI, MCP, AI, SDK and plugins share typed operations.
- **Offline-first:** local authoring does not require an account or cloud service.
- **Human-governed automation:** safe proposals, previews, validation, permissions and undo.
- **Agentic execution:** specialist agents work in parallel under a coordinating agent; evidence gates control dependencies, not routine human approval.
- **Evidence-based delivery:** tests, benchmarks, accessibility and independent feature scorecards support sign-off.

## Scope and disclaimer

SculptCraft is independent. ZBrush, Mudbox, Blender, Nomad Sculpt, MagicaCSG and other names are referenced only as workflow/research targets. SculptCraft is not affiliated with or endorsed by their owners. Do not copy proprietary source, assets, documentation, logos or trade dress. See [clean-room and IP policy](docs/security/license-and-ip.md).

## License and attribution

The repository is licensed under Apache License 2.0; see [LICENSE](LICENSE). Third-party dependencies, assets, test models and datasets require independent license/provenance review. Sources are maintained in [the source register](docs/research/sources.md).

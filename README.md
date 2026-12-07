# SculptCraft

**An experimental, open-source, clean-room digital sculpting and 3D creation application, built in Rust.**

[![CI](https://github.com/aliasfoxkde/SculptCraft/actions/workflows/ci.yml/badge.svg)](https://github.com/aliasfoxkde/SculptCraft/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Status: planning](https://img.shields.io/badge/status-planning-orange.svg)](docs/ROADMAP.md)

**Tags:** 3D sculpting · Rust · wgpu · WebAssembly · SDF · voxel · mesh · AI · CLI · MCP · SDK · plugins

> [!WARNING]
> SculptCraft is at the planning/bootstrap stage. No runnable application, verified sculpting feature, downloadable build, or production demo exists yet.

## Project

SculptCraft aims to make digital sculpting open, portable, automatable, extensible, and agent-native. The goal is not a superficial ZBrush skin. It is a coherent sculpting system with a deterministic document model, high-performance geometry engines, an artist-first interface, and one capability layer shared by GUI, CLI, SDK, MCP server, and plugins.

## Preview

Screenshots and live demo are pending the first verified vertical slice. The fastest planned evaluation path is a browser-based, client-rendered WebAssembly build; see [release strategy](docs/RELEASES.md).

## Start here

1. Read [INSTRUCTIONS.md](INSTRUCTIONS.md) before assigning agent work.
2. Review [planning](docs/PLANNING.md).
3. Use the [roadmap](docs/ROADMAP.md) and [atomic task index](docs/TASKS.md).
4. Review [research](docs/RESEARCH.md) before selecting technology or scope.

## Documentation navigation

| Reference | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | System boundaries and candidate Rust workspace |
| [Features](docs/FEATURES.md) | Capabilities and master GUI/control inventory |
| [Knowledge](docs/KNOWLEDGE.md) | Glossary and decision log |
| [Memory](docs/MEMORY.md) | Durable project state |
| [Planning](docs/PLANNING.md) | Product vision and strategic sequence |
| [Quality](docs/QUALITY.md) | TDD, coverage, audits and sign-off |
| [Research](docs/RESEARCH.md) | Competitors, SculptGL, MagicaCSG, technologies and skills |
| [Releases](docs/RELEASES.md) | Artifacts, CI/CD, staging and signing |
| [Roadmap](docs/ROADMAP.md) | Phases, milestones and exit gates |
| [Sessions](docs/SESSIONS.md) | Historical session index |
| [Tasks](docs/TASKS.md) | Atomic phase backlog and agent roles |

## Quick start

There is no application build yet. To review the plan:

```bash
git clone https://github.com/aliasfoxkde/SculptCraft.git
cd SculptCraft
git switch planning/sculptcraft-greenfield-bootstrap
```

The first engineering milestone is a tested Rust workspace and minimal interactive viewport, not immediate recreation of the full ZBrush feature set.

## Product principles

- **Rust-first core:** domain logic, geometry, commands, automation, and application services in Rust.
- **Two geometry families:** polygon meshes and signed-distance-field volumes are first-class, with explicit conversion boundaries.
- **One capability surface:** GUI, CLI, MCP, AI, SDK, and plugins share typed operations.
- **Offline-first:** local authoring and project files do not require an account or cloud service.
- **Human-governed automation:** AI proposes typed operations; authorization, preview, validation, commit, and undo remain explicit.
- **Artist-quality UX:** responsive feedback, low interaction friction, pen/touch support, accessibility, sensible defaults.
- **Evidence-based delivery:** tests, benchmarks, screenshots, accessibility checks, and scorecards support sign-off.

## Scope and disclaimer

SculptCraft is independent. ZBrush, Mudbox, Blender, Nomad Sculpt, MagicaCSG, and other names are referenced only as workflow/research targets. SculptCraft is not affiliated with or endorsed by their owners. Do not copy proprietary source, assets, documentation text, logos, or trade dress. See [clean-room and IP policy](docs/security/license-and-ip.md).

## License and attribution

The repository is licensed under Apache License 2.0; see [LICENSE](LICENSE). Third-party dependencies, assets, test models, and generated datasets must retain their own notices and pass license review. Sources are tracked in [the source register](docs/research/sources.md).

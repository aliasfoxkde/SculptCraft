# Contributing

SculptCraft is at an early planning stage. The repository plan and agent handoff are authoritative.

## Before a change
- Read the [agent handoff](../INSTRUCTIONS.md), relevant architecture/research pages and task file.
- Identify a stable SC task ID; for new ideas, write user problem and acceptance criteria first.
- Inspect branch/worktree and preserve other work.
- Architecture/product changes update the decision log and explain trade-offs.

## Workflow
1. Create a focused branch: `feat/<task-id>-short-name`, `fix/`, `docs/`, or `refactor/`.
2. Write/update behavior tests before or alongside implementation.
3. Keep PRs reviewable; split broad work.
4. Run affected checks and attach exact commands/results.
5. Update [docs/CHANGELOG.md](../docs/CHANGELOG.md) and relevant docs for user-visible/architectural changes.
6. Use the [pull request template](PULL_REQUEST_TEMPLATE.md) and include task IDs, evidence and residual risks.

## Rust standards
- Stable Rust unless ADR says otherwise; pin MSRV.
- rustfmt and Clippy with warnings denied.
- Explicit errors/context; avoid production unwrap/expect on recoverable or untrusted input.
- Safe Rust by default; unsafe requires narrow scope, safety comments, tests and review.
- Domain logic remains independent of UI/platform glue.
- Property/fuzz/regression tests for geometry and file parsers as appropriate.

## Review
Assess correctness, domain clarity, architecture, security, performance, tests, accessibility, portability, docs and scope discipline. No feature is complete before the 9.0/10 evidence gate.

## License
Contributions are under repository Apache-2.0 policy unless written agreement differs. Do not submit code, assets, datasets or documentation you cannot legally contribute.

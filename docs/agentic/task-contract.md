# Task Contract and Automatic Decomposition

The roadmap's SC-xxxx entries are **work packages**. Many are medium-sized outcomes, not leaf assignments. Do not hand an M/L/XL work package unchanged to a low-capability agent and call it atomic.

## Leaf task shape

Each executable leaf task must specify:
1. **ID and parent:** stable parent SC ID and child ID.
2. **Outcome:** one observable user or engineering result.
3. **Scope:** allowed files/modules and explicit non-goals.
4. **Inputs:** upstream contracts, fixtures, references and assumptions.
5. **Output:** code/docs/config/test artifact expected.
6. **Acceptance:** observable behavior, boundary/error cases and exact checks.
7. **Complexity:** XS or S by default; if larger, decompose again.
8. **Dependencies:** exact prerequisite task IDs.
9. **Owner profile:** required language/domain capability.
10. **Evidence:** commands, results, screenshots/benchmarks and commit.

## Decomposition rules

- One leaf should change one cohesive behavior or produce one verifiable artifact.
- A task with multiple independent outcomes is split.
- A task requiring architecture exploration and implementation is split into research/prototype, decision, and implementation.
- A task that spans more than one public interface is split by contract/adapter unless an integration task is explicitly required.
- A task whose scope cannot be estimated becomes a short discovery task with a time-box and a required next-task proposal.
- No leaf may be accepted solely because files were created or code compiles.

## Example: command transaction work package

A parent work package such as SC-0203 should be expanded before delegation into children similar to:
- SC-0203.a — define the command envelope and validation invariants;
- SC-0203.b — implement document revision checks;
- SC-0203.c — implement atomic commit/rollback for one simple command;
- SC-0203.d — implement undo/redo for that command;
- SC-0203.e — add invalid-input, stale-revision and rollback tests;
- SC-0203.f — add a small adapter contract test proving the GUI-facing path calls the same command service.

Actual children are generated from the current code and approved architecture; this example is illustrative, not a claim those child issues already exist.

## Acceptance test design

Tests assert public behavior and domain invariants, not private implementation details. For geometry, include reference fixtures, numeric tolerances, degeneracies, scale extremes and memory/time budgets. For UI, include realistic sequences, keyboard/focus, resize/high DPI, pointer/pen/touch and failure states. For persistence, include round-trip, migrations, corrupt/truncated files and interrupted saves.

## Complexity and delegation

XS <2 hours; S up to one focused day; M 1–3 days; L 3–5 days; XL epic. M+ items are work packages for decomposition/planning, not default assignments to junior agents. If an XS/S leaf grows, stop and split it instead of quietly expanding scope.

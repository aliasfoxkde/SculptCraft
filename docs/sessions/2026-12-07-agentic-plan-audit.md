# Session: Self-Audit and Agentic Roadmap Refactor

**Date:** 2026-12-07  
**Context:** User rejected the initial plan's implied stop after Phase 01 and requested a full audit/refactor toward autonomous multi-agent execution.

## Candid assessment of the first planning pass

The first pass created a useful documentation baseline, product direction, competitor scan, GUI inventory, quality rubric, release strategy and work-package list. However, it did not adequately encode the desired operating model.

Defects identified:
1. INSTRUCTIONS.md told the agent to complete Phase 01 and then start Phase 02, but did not explicitly require continuous execution through every subsequent phase.
2. Roadmap/task sequencing read as a serial phase waterfall. It lacked a dependency-driven scheduler and parallel workstreams.
3. The plan did not define an orchestration/control plane, specialist agent roles, file ownership, worker evidence, integration responsibility, retry/reassignment or recovery.
4. The 98 original SC items were described as atomic despite most being M-sized (1–3 day) work packages. They are not ready-made leaf tasks for constrained agents.
5. CLI/MCP were placed late; minimal agent-facing paths should be exercised when the shared command service is built.
6. Phase 11 was named in the roadmap but had no task file. Ongoing support/evolution was not a perpetual workstream.
7. Skill mapping omitted exact Cursor pstack swarm and never-block-on-the-human methods and did not explain how to adapt interactive skills for asynchronous autonomous execution.
8. CI had no path/change detection and could run unrelated jobs on docs-only changes.
9. Feature self-scoring and absent external artist evidence were not sufficiently guarded against.
10. Device/IoT/edge direction needed concrete peripheral, scanner and secure remote-worker scope rather than a vague future label.

## Refactor delivered in this revision

- Added docs/AGENTIC.md and orchestration, role, execution-loop, task-contract, dependency/parallelism, decision-policy and continuous-improvement specs.
- Rewrote INSTRUCTIONS.md so agents must continue across the entire roadmap and Phase 12.
- Reworked ROADMAP/TASKS into dependency-driven parallel workstreams and local evidence gates.
- Added Phase 11 scale/device ecosystem and Phase 12 perpetual operations work packages.
- Added an early CLI/MCP skeleton path to Phase 02 and clarified Phase 08 as expansion, subject to dependency update.
- Clarified that the original 98 entries are parent work packages, not all leaf tasks; introduced XS/S decomposition contract.
- Added explicit autonomy/escalation rules and retry/reassignment behavior.
- Added independent QA, non-fabricated user validation and three-iteration strategy-change policy.
- Expanded and corrected external skill references using inspected upstream skill paths.
- Added change-scope detector and path-aware CI so docs-only work does not trigger Rust suites and unrelated work does not trigger unrelated jobs.
- Added decision-log entries for continuous agentic execution, local phase gates, decomposition, change-aware CI and early automation.

## Remaining known gaps

- GitHub repository settings (rulesets, private vulnerability reporting, security switches, environments) still require owner action because they cannot be changed through the available repository file/branch operations.
- The GitHub Project/issue board is not yet created/populated. Work-package docs are durable planning source; operational leaf-task tracking should move into GitHub issues/Project once configured.
- The work-package catalogue still requires just-in-time child decomposition for many M tasks; it intentionally avoids inventing hundreds of code-level child tasks before the architecture and repository exist.
- The new change detector must pass its first Actions run before considered validated.
- No application code has been written; this remains a planning/governance PR.

## Operating correction

Do not ask the user to authorize each phase. Agents make reversible evidence-backed decisions, pass local gates, and proceed. Human attention is reserved for legal/IP, private-data, credential/cost, irreversible publication and explicit product-direction issues. A blocked task must not stop independent work.

## Next
Verify cross-document links and latest CI. Update PR summary with audit findings. Keep branch open for human review, then integrate and execute all dependency-ready roadmap work.

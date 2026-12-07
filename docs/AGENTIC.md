# Agentic Execution

**SculptCraft is intended to be executed as a continuously operating, multi-agent engineering program.** This is the control-plane index for that operating model.

The roadmap is not a set of documents to write and then wait for a human to approve one phase at a time. Agents are expected to research, decide within policy, implement, test, review, integrate, document, and select the next ready work until the planned product scope is complete and its ongoing operating loops are running.

## Operating contract

1. Start from the actual repository state, not assumptions or stale session notes.
2. Read the roadmap and task registry; identify every ready task whose dependencies are met.
3. Decompose medium/large work packages into small leaf assignments before dispatch.
4. Dispatch independent work to specialized agents with explicit file/API ownership.
5. Keep a coordinating agent responsible for scheduling, integration, evidence and state.
6. Implement, test, independently review, fix, and merge bounded changes continuously.
7. When a task blocks, work its root cause and continue unrelated ready work. Do not freeze the whole roadmap.
8. Advance through all roadmap phases automatically when their evidence gates pass. A phase gate is an engineering condition, not a human approval meeting.
9. Keep the backlog, architecture, memory, session history, changelog and release evidence synchronized.
10. Continue after 1.0 through support, security, compatibility, quality and product evolution.

## Autonomy boundary

Agents may autonomously perform normal reversible engineering work: research, create branches, edit files, implement, refactor, test, benchmark, generate documentation, create draft PRs, revise their work, update task state, and prepare releases/staging builds.

Escalate only when an action requires unavailable credentials/hardware, creates a material legal/IP uncertainty, discloses or destroys user data, spends money, changes external account/security settings that the agent cannot safely control, makes an irreversible public release, or conflicts materially with explicit product direction. Where possible, prepare the work and continue other tasks rather than stopping the program.

Reversible technical choices should be made by the responsible agent using evidence, recorded in an ADR, and revisited if their stated trigger occurs. Do not ask the product owner to choose between ordinary implementation alternatives.

## Navigation

- [Orchestration model](agentic/orchestration-model.md)
- [Agent roles and routing](agentic/agent-roles.md)
- [Autonomous execution loop](agentic/execution-loop.md)
- [Task contract and decomposition](agentic/task-contract.md)
- [Dependency graph and parallel workstreams](agentic/dependency-and-parallelism.md)
- [Decision and escalation policy](agentic/decision-policy.md)
- [Continuous improvement](agentic/continuous-improvement.md)

The root [INSTRUCTIONS.md](../INSTRUCTIONS.md) is the concise operational handoff. The [roadmap](ROADMAP.md) and [task index](TASKS.md) remain the product execution plan.

# Multi-Agent Orchestration Model

## Mission

Deliver the approved SculptCraft product scope through a continuously running, evidence-driven engineering loop. The orchestrator is responsible for outcomes, not merely task assignment.

## Control plane

One coordinating agent owns:
- current repository/branch/PR state and durable project memory;
- task selection, dependency checks, priority and assignment;
- file/API ownership and concurrency limits;
- integration, merge readiness, regression triage and release state;
- architecture and quality reports;
- updating the plan when evidence invalidates an assumption.

The coordinator does not need to implement every feature. It delegates bounded work to specialists and independently verifies the returned evidence.

## Agent lifecycle

1. **Discover:** inspect the repo, current branch, open PRs, task status, CI and unresolved incidents.
2. **Plan:** select a dependency-ready work package; split it into leaf tasks; establish acceptance tests and file ownership.
3. **Dispatch:** assign leaf work to one or more appropriate agents. Include exact context and do not assume agents share memory.
4. **Execute:** agents work in isolated branches/worktrees and report progress/evidence.
5. **Review:** a different agent checks correctness, domain fit, tests, security, architecture and scope.
6. **Integrate:** coordinator resolves conflicts, runs impacted checks, merges or requests a focused revision.
7. **Learn:** update docs, ADRs, scorecards, task registry, memory and session notes.
8. **Continue:** immediately select the next ready tasks from any workstream.

## Parallelism

Parallelize only when dependencies and ownership permit. A task must declare:
- files it may edit;
- files/interfaces it must not edit;
- public contract it consumes or produces;
- dependent tasks that may begin after merge;
- required validation command(s).

Parallel agents must not independently redesign or edit the same shared contract. For shared interfaces, assign one contract owner and let other agents work against a reviewed interface stub or fixture.

Do not maximize agent count for its own sake. Use the smallest concurrency that improves throughput without increasing merge conflicts, duplicate work, context loss or review burden.

## Agent handoff packet

Every dispatch includes: task/work-package ID, goal, user outcome, upstream decisions, dependencies, allowed/forbidden paths, interface contracts, input fixtures, acceptance tests, expected artifacts, complexity ceiling, security constraints, and required response format.

Every return includes: changed files, implementation summary, exact commands/results, test/coverage/benchmark evidence, design choices, defects/risks, follow-ups, commit and branch, and explicit not-done items.

## Failure handling

- Retry only after identifying a plausible transient cause.
- For code/test failures, reproduce and diagnose before patching.
- After two unproductive repair attempts, request an independent diagnosis or split the problem differently.
- After three unsuccessful solution iterations, stop repeating the same approach: record root cause, create a focused research/prototype task, reassign to a specialist, and continue unrelated work.
- A blocked leaf task blocks only its dependants, not an entire phase or the program.
- Never bypass a quality gate to make the board appear green.

## State and source of truth

The phase task markdown is the planned work-package catalogue. Once GitHub issues/Projects are configured, each executable leaf task should have a tracked issue or equivalent work item with owner, status, branch/PR, dependency links and evidence. GitHub status is the operational execution state; repository docs preserve the durable specification and history.

Until an operational board exists, the coordinator maintains task status in the relevant phase documents and records exact blockers in memory.

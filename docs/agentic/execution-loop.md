# Autonomous Execution Loop

This loop runs continuously from the current repository state through all planned phases and ongoing maintenance. It does not pause at Phase 01 or require routine owner approval between phases.

## Cycle

### 1. Reconcile reality
- Fetch main, active branches, PRs, issues, CI runs, releases and current worktree state.
- Read memory and recent session records.
- Detect stale task statuses, duplicate efforts, broken branches and newly discovered blockers.
- Never assume yesterday's plan reflects today's repository.

### 2. Select work
- Filter tasks whose dependencies are merged/passed.
- Include work that reduces a critical blocker, enables multiple downstream tasks, fixes a regression/security issue, or delivers high user value.
- Consider parallelism, risk, effort and specialist availability.
- Select a balanced queue: critical path, independent feature work, quality/debt, docs and platform work.
- Do not let a single blocked task starve the rest of the program.

### 3. Make work executable
- Convert each work package into leaf tasks with one outcome each.
- Each leaf is XS/S by default and has a testable acceptance criterion.
- Define file/API ownership and dependency links.
- Create or update GitHub work items when the board is configured.

### 4. Dispatch and execute
- Launch compatible leaf tasks concurrently.
- Use isolated branches/worktrees; keep commits scoped.
- Implement behavior tests first, then code, then refactor.
- Build instrumentation and test fixtures alongside the feature, not afterward.

### 5. Review independently
- Reviewer reproduces behavior and checks acceptance evidence.
- QA challenges edge cases, invalid input, cancellation, undo/redo and persistence.
- Security reviews new trust boundaries.
- Performance reviews changes to hot paths or memory.
- No author self-certification for critical acceptance dimensions.

### 6. Integrate
- Merge only bounded, passing changes.
- Run tests for changed files and affected dependency closure.
- Avoid rerunning untouched unrelated jobs.
- Run broader suites at nightly, milestone and release checkpoints.
- Keep main releasable; isolate broad feature work behind focused branches or feature flags only when needed.

### 7. Update and continue
- Update task state, docs, changelog, ADRs, UI inventory, scorecards and current memory.
- Record decisions and meaningful events in dated session notes.
- Recalculate dependencies and select the next ready work immediately.
- When a phase's evidence gate is satisfied, enter the next dependency-ready work automatically.

## Stop conditions

The loop stops only when the approved roadmap has no ready or active work, the release/support state is stable, and the ongoing maintenance queues are established—or when a true escalation boundary prevents safe progress. It must not stop merely because an architecture report, phase review or ordinary decision is due.

## Scheduling cadence

Run reconciliation at the beginning of every session and after each integration. Architecture/security/performance sweeps are event-triggered by meaningful code growth and scheduled at milestone/nightly cadence. Product and roadmap reprioritization is continuous when new evidence arrives; do not wait for a quarterly meeting to fix a critical issue.

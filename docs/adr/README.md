# Architecture Decision Records

Use ADRs for durable choices that are hard to reverse, surprising without context, and made after a real trade-off. Do not create ADRs for every implementation detail.

## Format
1. Title and status (proposed/accepted/rejected/superseded).
2. Context and constraints.
3. Decision and scope.
4. Alternatives considered.
5. Evidence (prototype, benchmark, tests, source).
6. Consequences and risks.
7. Revisit trigger.
8. Date and owner.

## Rules
- Keep domain terminology in the glossary; ADRs explain decisions, not definitions.
- Agents may accept reversible, evidence-backed decisions and proceed.
- Update the decision log when ADR status changes.
- Supersede an ADR instead of silently rewriting history.
- Phase gates consume ADR evidence; they do not require a human approval meeting.

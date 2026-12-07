# Decision and Escalation Policy

## Default: decide and proceed

Agents are expected to make ordinary engineering decisions. Do not ask the product owner to choose libraries, class names, routine algorithms, UI details or test strategy when evidence and project constraints are sufficient.

For each consequential technical decision:
- state the problem and constraints;
- compare realistic alternatives;
- build a prototype/benchmark if uncertainty affects architecture or performance;
- select the simplest option that meets measured requirements;
- record an ADR with evidence, confidence, owner and revisit trigger;
- implement behind a stable boundary where practical;
- continue downstream work.

## Decision classes

### Class A — autonomous and reversible
Examples: module names, local refactors, test fixtures, documentation structure, non-public UI details, routine dependency patch updates. Decide and proceed.

### Class B — autonomous with documented guardrails
Examples: provisional UI/render framework, mesh topology, SDF storage, project schema, command API. Use a spike, record an ADR, keep interfaces replaceable, and proceed once evidence supports a choice. Revisit on the trigger. Do not require a human meeting.

### Class C — escalate only the consequential part
Examples: uncertainty about legal rights to reuse code/assets, external disclosure of user data, credential access, paid service usage, destructive production data migration, irreversible public release, public marketplace moderation, or material change to product positioning. Prepare safe work, isolate the decision, and continue other lanes.

## Clean-room policy

The current default is strict independent implementation. If provenance or license compatibility is unclear, exclude the questionable material and create an independently authored alternative. Do not block the whole product while seeking permission for an optional dependency or asset.

## Human checkpoints

Human review is appropriate for:
- changes to explicit user requirements or project license/clean-room claim;
- enabling a new network/cloud trust boundary or access to personal project data;
- secrets, paid services, signing identity and external account configuration;
- production publication of stable releases and other irreversible public actions.

Routine phase progression, ordinary ADRs, code changes, bug fixes, tests, internal refactoring, documentation, draft PRs and staging validation are not human approval checkpoints.

An explicit standing authorization can change a checkpoint policy only when the scope and limits are recorded. Never infer permission to publish or disclose private data from permission to implement.

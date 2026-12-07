# AI, CLI, MCP, SDK and Plugins

## One capability layer
CLI, MCP, AI, SDK and plugins adapt the same typed commands and queries. Do not duplicate mesh mutation, validation, history or persistence.

## CLI
A minimal headless inspect/edit smoke path begins in Phase 02 with the command core. Expand into project info/validate/repair/migrate; object inspection; import/export; geometry validation/remesh; render/bake/thumbnail; asset/plugin inspection. Provide readable output and stable JSON, meaningful exit codes and headless execution where possible.

## MCP
Start with a read-only inspection smoke path over local stdio in Phase 02. Expand with the official Rust SDK candidate (rmcp). Tools include inspect project/scene/object/geometry; create primitive; transform; brush/stroke; mask; voxel remesh; SDF Boolean; mesh validate; export; preview; history/undo/redo. Requests include project revision/idempotency key; responses include changed IDs, warnings, resource estimates, timing and machine error codes.

Read-only inspection is default. Mutations require a granted capability. Low-risk reversible mutations may run under an explicit scoped session policy without prompting on every call. Destructive, costly, privacy-sensitive or external actions require preview and confirmation. Begin with stdio. HTTP requires authentication, explicit bind, origin controls, rate limits and visible enablement.

## AI
Staged: explain/inspect; propose tools/settings; suggest cleanup/remesh/mask/retopo/material/export; generate/import base meshes; optional local/remote providers. Support BYO keys, local adapters, model capability discovery, cost/privacy controls and offline fallback. AI output is untrusted: turn it into typed proposals, validate parameters/resources, show preview/diff, preserve provenance and undo, and allow cancellation. Require confirmation for destructive or external actions, not harmless local operations already authorized by policy.

## SDK/extensions
Versioned API; do not promise stable Rust ABI. Default to WASM Component Model sandbox with capability grants, fuel/time and memory quotas, host-mediated document edits. Native extensions later and opt-in. Manifest contains ID/version/API/license/publisher/capabilities/dependencies/entrypoint/hash. Require examples, harness, compatibility/deprecation policy and install/revoke/remove workflow. Marketplace only after signing, moderation, vulnerability response and rollback exist.

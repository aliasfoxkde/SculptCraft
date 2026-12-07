# AI, CLI, MCP, SDK and Plugins

## One capability layer
CLI, MCP, AI, SDK and plugins adapt the same typed commands and queries. Do not duplicate mesh mutation, validation, history or persistence.

## CLI
Start with project info/validate/repair/migrate; object inspection; import/export; geometry validation/remesh; render/bake/thumbnail; asset/plugin inspection. Provide readable output and stable JSON, meaningful exit codes and headless execution where possible.

## MCP
Evaluate official Rust SDK rmcp. Initial tools: inspect project/scene/object/geometry; create primitive; transform; set brush/apply stroke; mask; voxel remesh; SDF Boolean; mesh validate; export; preview; read history/undo/redo. Read-only by default. Mutations require capability. Destructive/expensive/external actions require preview and confirmation. Requests include project revision/idempotency key; responses include changed IDs, warnings, resource estimates, timing and machine error codes. Begin with local stdio. HTTP requires authentication, explicit bind, origin controls, rate limits and visible enablement.

## AI
Staged: explain/inspect; propose tools/settings; suggest cleanup/remesh/mask/retopo/material/export; generate/import base meshes; optional local/remote providers. Support BYO keys, local adapters, model capabilities, cost/privacy controls and offline fallback. AI output is untrusted: preview/diff, validate parameters/resources, confirm destructive/external actions, preserve provenance and undo, allow cancel/stop.

## SDK/extensions
Versioned API; do not promise stable Rust ABI. Default to WASM Component Model sandbox with capability grants, fuel/time and memory quotas, host-mediated document edits. Native extensions later and opt-in. Manifest contains ID/version/API/license/publisher/capabilities/deps/entrypoint/hash. Require examples, harness, compatibility/deprecation policy and install/revoke/remove workflow. Marketplace only after signing, moderation, vulnerability response and rollback exist.

# Staging and Production Promotion

## Environments
- PR preview: temporary Cloudflare Pages review build, no production secrets, isolated sample projects.
- Staging: protected candidate deployment for browser/smoke/accessibility/update validation.
- Production: manual approval promotes the already-built immutable artifact; do not rebuild.

## Flow
Source commit → build/tests/coverage/security → SBOM/provenance/signature → staging → human acceptance → same artifact to production.

Record commit, workflow, builder, digest and approver; digests must match.

Cloudflare serves CSR-first static output. Version WASM/assets and choose cache headers carefully. Do not introduce unsafe service-worker update races across project-schema versions.

Create GitHub staging/production environments with restricted refs and scoped secrets. Required reviewers depend on plan/visibility; verify support. Keep previous artifact for rollback. Do not mutate tags or overwrite released assets.

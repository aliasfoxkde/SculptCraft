# Domain Model

Initial ubiquitous language; refine through behavior tests and ADRs.

## Core concepts
- **Project:** persistent package of documents, assets, settings, metadata and optional history.
- **Document:** editable source of truth for a modeling session.
- **Scene:** collection of scene objects, groups, cameras, lights and environment.
- **Scene object:** identity-bearing node with transform, visibility, selection and geometry/appearance components.
- **Geometry representation:** typed payload such as polygon mesh, SDF volume, sparse voxel field, curve or instance.
- **Mesh:** vertices, edges, faces, topology and attributes.
- **Volume:** sampled implicit field with explicit sign, units, bounds, resolution and storage.
- **SDF:** signed distance field; field value encodes distance to surface (exact/approximate per representation).
- **CSG:** Boolean/smooth composition: union, subtract, intersection, trim, blend.
- **Layer:** ordered editable contribution to geometry/appearance, with visibility, strength and blend semantics.
- **Modifier:** nondestructive parameterized operation.
- **Brush:** operation definition: radius, strength, falloff, spacing, alpha, pressure and supported modes.
- **Stroke:** ordered input samples plus tool state and evaluated operation data.
- **Mask:** spatial influence constraint.
- **Face set:** semantic mesh face group.
- **Command:** typed domain action request.
- **Transaction:** atomic validated mutation with rollback/undo.
- **Operation journal:** ordered transaction/revision records and checkpoints.
- **Snapshot:** immutable document/geometry revision for render and background jobs.
- **Asset:** reusable model, brush, alpha, material, environment, preset or reference with provenance/license.
- **Capability:** explicit permission given to agent/plugin/automation session.
- **Agent proposal:** structured commands with rationale/impact, not yet applied.

## Identity/invariants
Persistent entities use stable IDs; UI labels are not identity. References survive save/reopen/migrations. Document revision validates async jobs. Coordinate system, units, axis, handedness, winding, normals and transform semantics are explicit. Mesh checks include valid indices, finite coordinates, topology and attribute consistency. Volume checks include sign, sample spacing, bounds, transform, precision and error. Conversion reports approximation/resolution and cannot silently discard supported data.

Commands declare preconditions, effects, target IDs, resource estimate, cancellation and undo. Long operations never publish partial authoritative state.

## Open questions
Project/document cardinality, topology representation, stroke source vs evaluated delta, sparse volume structure, hybrid layer evaluation, replay vs checkpoints, collaboration conflict model. Resolve with prototype and ADR, not assumption.

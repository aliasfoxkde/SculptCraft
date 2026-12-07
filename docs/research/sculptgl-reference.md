# SculptGL Reference Assessment

Upstream: https://github.com/stephomi/sculptgl. GitHub marks it archived in January 2026 and the README says development stopped as the author moved to Nomad Sculpt. Source includes MIT License attributed to Stéphane GINIER (2019).

The aliasfoxkde/sculptgl fork has also been inspected: it includes upstream source layout plus PWA/Cloudflare configuration, workers and deployment scripts. Its deployment notes are useful history, but self-reported offline percentages are not independent benchmarks.

## Useful reference
Baseline brush and viewport behavior, mesh sculpt workflows, browser-first access, simple I/O/project-state and repeatable observable test scenarios.

## Clean-room boundary
MIT permits some reuse under notice obligations, but direct porting/translation does not fit the current strict clean-room requirement. Default:
1. Research role studies observable workflows/public docs and creates neutral requirements.
2. Do not copy source-derived implementation structure into specs.
3. Independent Rust implementation receives neutral spec, not source code.
4. Separate QA compares to behavioral tests and records intentional improvements.
5. Track provenance of every code/asset contribution.

If MIT reuse is explicitly approved later, list exact files, preserve MIT notice/attribution, review provenance and qualify the clean-room claim for reused portions. Legal review required.

Do not include original product icons, models, HDRIs, brushes, alphas, textures or screenshots without verified permission. SculptGL is a useful behavior reference, not a Rust architecture or performance blueprint.

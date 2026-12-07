# Performance Targets

These are benchmark-design hypotheses, not measured application performance. Establish baselines in phase 01 and update via ADR.

## Workloads
Small primitive/blockout; medium multi-million polygon sculpt; large tens-of-millions mesh or multiple sparse volumes; extreme memory/cancellation/save stress.

Record GPU/driver, CPU, RAM, OS, backend, build profile, scene revision and tool settings.

## Metrics
p50/p95 input-to-visible-frame latency; brush samples/vertices per second; mesh update/spatial-index rebuild; SDF Boolean and extraction time; peak CPU/GPU memory; project open/save size/time; export duration/geometric error; startup-to-first-frame; WASM download and browser memory.

Profile the full workflow, isolate the bottleneck, change one aspect and remeasure with correctness regression. Never sacrifice validity, determinism or saved detail for headline FPS.

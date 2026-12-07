# Feature and GUI Acceptance Rubric

Score every user-facing feature/important control from 0–10 against evidence.

| Dimension | Weight | Assessment |
|---|---:|---|
| Functional correctness | 20% | Advertised behavior, edge cases, invariants |
| Artist workflow/usability | 15% | Discoverability, friction, defaults, feedback |
| Performance/responsiveness | 15% | Latency, throughput, memory, cancellation |
| Automated verification | 15% | Behavior, boundary, regression, property, fuzz, integration |
| Reliability/recovery | 10% | Undo/redo, save/reopen, failure/context recovery |
| Accessibility/input | 10% | Keyboard, focus, labels, contrast, DPI, stylus/touch |
| Interoperability | 5% | Project format and import/export |
| Documentation/help | 5% | Accurate labels, shortcuts, examples, constraints |
| Security/privacy | 5% | Validation, permissions and safe failures |

Pass only if weighted total >=9.0, every critical dimension >=9, no critical/high defect remains, applicable platforms/input variants pass, and evidence is attached. Do not round 8.95 up.

## Scorecard
| Dimension | Score | Evidence |
|---|---:|---|
| Functional correctness | /10 | Behavior tests/repro scenario |
| Artist workflow | /10 | Task study/video/screenshot/feedback |
| Performance | /10 | Hardware, scene, p50/p95, baseline |
| Verification | /10 | Tests, coverage, fuzz/property/mutation |
| Reliability | /10 | Undo/redo/save/reopen/cancel/errors |
| Access/input | /10 | Keyboard/focus/screen reader/stylus/touch |
| Interoperability | /10 | Round-trip tests |
| Documentation | /10 | Help/tooltip/shortcut ref |
| Security/privacy | /10 | Threat review and tests |
| **Weighted total** | **/10** | Must be >=9.0 |

## Hill climb
Define one user task → capture baseline evidence → identify largest bottleneck → change one cohesive aspect/add regression tests → compare and inspect adjacent regressions → repeat → independent reviewer reproduces → sign off with artifact links.

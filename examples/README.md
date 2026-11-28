# Feature examples

These eight examples are small, readable rewrites inspired by patterns in projects you created. They are **not** copied files, product-specific docs, or complete products. The purpose is to make useful ideas easy to inspect and adapt without inheriting an old project's assumptions.

| Folder | Source project | Language | Reusable pattern |
|---|---|---|---|
| [`deterministic_state/`](deterministic_state/README.md) | `_NUL` | JavaScript | Seeded state, validated snapshot restore, bounded history |
| [`purpose_gate/`](purpose_gate/README.md) | `pyai` | Python | Shared immutable purpose, gate before/after agent work, finite call limit |
| [`visual_hysteresis/`](visual_hysteresis/README.md) | `fish_on` | Python | Resolution-independent region and stable threshold transitions |
| [`typed_calculator/`](typed_calculator/README.md) | `DragCalc` | TypeScript | Pure typed calculation and explicit input validation |
| [`api_adapter/`](api_adapter/README.md) | `kobold_horde_proxy_jai` | Python | Request-shape adapter and bounded async-job polling |
| [`canvas_animation/`](canvas_animation/README.md) | `MatrixRain` | JavaScript | Single animation loop, resize handling, cleanup, delta-time cap |
| [`static_page/`](static_page/README.md) | `tigersmith12.github.io` | HTML/CSS | Semantic landmarks, keyboard navigation, responsive page |
| [`versioned_workflow/`](versioned_workflow/README.md) | `ai-workspace-template` | Node.js / GitHub Actions | Versioned PR checks and documented owner-review policy |

Each folder has its own brief guide. Tests use built-in Node.js or Python libraries; the browser demos are standalone static files. Copy only patterns that match your project and update their assumptions, limits, and tests.

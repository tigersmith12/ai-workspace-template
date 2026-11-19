# AI-Assisted Project Template

A small, language-flexible starting point for projects where AI agents help write or maintain code. It provides project instructions, a project definition, a living plan, a review-first GitHub workflow, and small feature examples.

It does **not** prescribe an application architecture, framework, AI provider, or product. Keep what fits; remove what does not.

## Start a project

1. Copy the files and folders that fit your new repository.
2. At project start, define its purpose, constraints, architecture, and commands in [`project.md`](project.md). Keep that file stable and update it when the project itself changes.
3. Maintain [`plan.md`](plan.md) as the living work plan. The agent should update progress and next steps as work changes.
4. Tailor [`AGENTS.md`](AGENTS.md) to the project's actual rules; do not inherit constraints that do not apply.
5. Choose a version line such as `v0.01` and configure that branch to require your approval before merge. See [`GITHUB.md`](GITHUB.md).
6. Copy only the examples you want. Each has a short guide, a small implementation, and tests where practical.

## What's here

| Path | Purpose |
|---|---|
| `AGENTS.md` | General agent working agreement; adapt to the project. |
| `project.md` | Project definition written at startup and maintained as reality changes. |
| `plan.md` | Living plan updated throughout the project. |
| `GITHUB.md` | Version-line, branch, PR, and approval workflow. |
| `.github/` | Pull-request template and optional CI checks. |
| `scripts/check-naming.mjs` | Dependency-free version / branch / PR / tag validator. |
| `tests/` | Tests for this template's versioning tool and guidance for project tests. |
| `examples/` | Eight small, documented patterns inspired by the projects you created. |
| `templates/task-brief.md` | Optional one-task input brief; not tied to a model or app. |

## Run the checks

Requirements: Node.js 22.6 or newer and Python 3.10 or newer. There are no npm runtime dependencies.

```bash
npm test                 # Node and TypeScript example tests
npm run test:python      # Python example tests
npm run test:all         # Both sets
npm run check:naming     # Current version and branch
npm run branch:suggest -- feat add-a-small-feature
```

For a project with Python dependencies, add its install step to CI rather than putting those dependencies into this template.

## Example index

The examples are small rewrites of reusable patterns, not copies or complete versions of the original products.

| Example | Language | Pattern | Inspired by |
|---|---|---|---|
| [`deterministic_state`](examples/deterministic_state/README.md) | JavaScript | Repeatable state and validated snapshot restore | `_NUL` |
| [`purpose_gate`](examples/purpose_gate/README.md) | Python | One shared task purpose, policy hooks, bounded agent steps | `pyai` |
| [`visual_hysteresis`](examples/visual_hysteresis/README.md) | Python | Normalized region and stable threshold transitions | `fish_on` |
| [`typed_calculator`](examples/typed_calculator/README.md) | TypeScript | Pure calculation with explicit input validation | `DragCalc` |
| [`api_adapter`](examples/api_adapter/README.md) | Python | Request normalization and bounded async-job polling | `kobold_horde_proxy_jai` |
| [`canvas_animation`](examples/canvas_animation/README.md) | JavaScript | A single animation loop with resize and cleanup | `MatrixRain` |
| [`static_page`](examples/static_page/README.md) | HTML/CSS | Semantic, keyboard-friendly static page structure | `tigersmith12.github.io` |
| [`versioned_workflow`](examples/versioned_workflow/README.md) | Node.js / GitHub Actions | Versioned PR validation and owner-review workflow | `ai-workspace-template` |

Examples are educational starting points, not security guarantees or production-ready apps. Review and test them for your own context.

## License

No license is selected in this template. Choose one before redistributing it or a project built from it.

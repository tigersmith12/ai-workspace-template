# ai-workspace-template

A reusable template for **any project that uses AI agents as code assistants**.

Distilled from real repos (`_NUL`, `pyai`, `fish_on`, `DragCalc`, `kobold_horde_proxy_jai`) — the patterns that actually worked: handoff docs, purpose-seed + safety-gate, deterministic tests, bounded soak tests, version-synced branch/PR naming, and CI gates.

## What you get

| File | Purpose |
|---|---|
| `AGENTS.md` | **Start here.** Agent operating rules for any project. Copy to your repo root. |
| `project.md` | Session handoff template — goals, constraints, file map, architecture, commands, test coverage. |
| `plan.md` | Roadmap template — baseline checklist + ordered work + next checkpoint. |
| `GITHUB.md` | Branch / PR / tag / version guide (`v<M>.<MM>.xxx` → `[v<M>.<MM>.<PPP>]`). |
| `.github/pull_request_template.md` | PR checklist with impact & constraints check. |
| `.github/workflows/ci.yml` | Generic test gate (Node + Python). |
| `.github/workflows/branch-naming.yml` | Naming + version-sync CI (from `_NUL`). |
| `scripts/check-naming.mjs` | Zero-dependency validator + version helpers. Adapt the `validateVersionSync` paths. |
| `tests/` | Copy-paste test patterns: naming, determinism, malformed-rejection, soak/bounds, safety-gate. |
| `templates/` | Fill-in templates for new projects. |

## How to adopt (5 minutes)

1. **Copy the core docs** into your new repo root:
   ```bash
   cp AGENTS.md project.md plan.md GITHUB.md README.md your-repo/
   cp -r .github scripts tests templates your-repo/
   ```
2. **Fill in the placeholders** — search for `{{PROJECT_NAME}}`, `{{...}}` in each file.
3. **Adapt `scripts/check-naming.mjs`** — update `validateVersionSync()` to check *your* version files (e.g. `package.json`, `src/engine.js`, `index.html` → your equivalents).
4. **Pick your test patterns** — keep the ones that fit (Node `node:test` or Python `unittest`). Delete the rest.
5. **Wire CI** — enable `.github/workflows/ci.yml` + `branch-naming.yml`. Run `npm test` / `python -m unittest discover` locally first.

## Core ideas (the short version)

- **Read the handoff first.** `project.md` + `README.md` + `package.json` before changing anything.
- **Purpose seed before execution.** Every request gets a one-use seed: goal, success criteria, constraints, non-goals, exploration guidance. Share it with every agent role.
- **Gate before you run.** Validate the request *and* every agent proposal. Denied = no partial output. Malformed input must never mutate the running world.
- **Determinism is a feature.** Seeded PRNG, snapshot → restore → step must reproduce bit-for-bit. Test it.
- **Bound everything.** Max concepts / memories / artifacts / snapshot bytes / RAM. Prove it with a soak test (100k ticks / long run).
- **Version sync is enforced.** One version, checked in CI across all files. Branches use `.xxx`, PRs resolve to `.001`, `.002`, …
- **Be precise.** Distinguish mechanism from emergent state, source builds from installers, low-memory mode from a hard cap. Never claim consciousness / safety / budget you don't have.

See `AGENTS.md` for the full rules.

## License

MIT — copy freely, no attribution required.

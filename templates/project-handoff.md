# {{PROJECT_NAME}} — Project Handoff

> **Start here in a new session.** This file captures the user's goals, the current implementation, test results, constraints, and unresolved decisions. Application code was frozen at handoff; the subsequent request was limited to preparing the source for GitHub import.
>
> _Template note: delete this note when you fill in the real handoff. Keep the section numbers — agents and humans navigate by them._

## 1. Project summary

{{PROJECT_NAME}} is a **{{one-sentence description}}**.

The original request was to {{user's original goal}}. The user specifically requested {{key constraint, e.g. "a non-LLM approach, referencing early symbolic AI"}}. The implementation therefore uses {{hand-written rules / deterministic skills / etc.}} — not {{what it deliberately avoids: a language model, neural network, training corpus, prompt, API, or cloud service}}.

The agent begins without {{what it starts without: object names, a taxonomy, a dictionary, semantic values, authored world laws, or a final objective}}. During a run it can:

- {{capability 1}}
- {{capability 2}}
- {{capability 3}}
- {{capability 4}}

This is an experiment in **{{framing, e.g. "semantic bootstrapping"}}**, not a {{claim it does NOT make: consciousness or AGI claim}}. The mechanisms — {{time, a body, energy, sensory vectors, memory, similarity clustering, movement, attention, and combination}} — are engineered. Observer translations are interface scaffolding, not meanings supplied to the agent.

## 2. User priorities and constraints

1. **{{Constraint 1, e.g. "No LLM and no runtime network dependency."}}** Preserve this unless the user explicitly changes direction.
2. **{{Constraint 2, e.g. "Persistent worlds."}}** Reloads and app restarts must restore the same running agent, not start over.
3. **{{Constraint 3, e.g. "Desktop-companion experience."}}** Small, draggable, pinnable window with a full lab view and tray behavior.
4. **{{Constraint 4, e.g. "Accessible distribution."}}** Packaged recipients should not need Node, npm, source files, API keys, or internet access.
5. **{{Constraint 5, e.g. "Desired RAM ceiling: about 256 MB total."}}** The current Electron version does **not** reliably meet this requirement. Do not claim otherwise.
6. **Transparency.** Clearly distinguish hard-coded mechanisms from emergent run state and distinguish source builds from recipient-ready installers.

## 3. Current file map

| Path | Purpose |
| --- | --- |
| `index.html` | {{Semantic browser/desktop shell loading `src/styles.css`, `src/engine.js`, and `src/app.js`}} |
| `src/engine.js` | {{Pure zero-dependency, DOM-free deterministic simulation, snapshot persistence, and `{{PROJECT}}-ontology` export/validate/import core}} |
| `src/app.js` | {{Browser & Electron UI controller, Canvas 2D renderer, sticky Lab/Companion modes, autosave, and `window.__{{PROJECT}}_LAB__` hook}} |
| `src/styles.css` | {{Stylesheet with sticky Lab `.topbar`, sticky `.mind-panel`, sticky `<dialog>` headers, `100dvh` iframe viewport rules, and Companion layout}} |
| `desktop/main.cjs` | {{Electron lifecycle, single BrowserWindow, companion/lab switching, tray, pinning, window state, native JSON save dialogs, low-memory mode}} |
| `desktop/preload.cjs` | {{Context-isolated IPC bridge exposed as `window.{{project}}Desktop`}} |
| `assets/icon.png` | {{Generated 512×512 application/tray icon}} |
| `package.json` | {{Node engine, Electron scripts, `world:inspect` CLI, electron-builder targets, app metadata}} |
| `scripts/check-naming.mjs` | {{Zero-dependency validator & version sync utility}} |
| `scripts/headless-harness.mjs` | {{Zero-dependency Node `vm` UI/DOM harness}} |
| `scripts/inspect-world.mjs` | {{Fast CLI world runner & ontology inspector (`npm run world:inspect`)}} |
| `scripts/measure-memory.mjs` | {{Live PSS/RSS & 100,000-tick soak budget profiler (`npm run bench:memory`)}} |
| `tests/naming.test.mjs` | {{`node:test` suite for branch/PR/tag rules, version sync, and JS syntax integrity}} |
| `tests/simulation.test.mjs` | {{`node:test` suite for seed determinism, snapshot round-trips, malformed import rejection}} |
| `tests/soak.test.mjs` | {{`node:test` suite for reload deduplication and 100,000-tick bounds}} |
| `.github/workflows/desktop-builds.yml` | {{Native Windows/macOS/Linux build matrix with pre-build test gate}} |
| `.github/workflows/branch-naming.yml` | {{Fast CI check validating branch names, PR titles, tags, and version sync}} |
| `.github/pull_request_template.md` | {{Pull request checklist & `[vX.Y.Z] <type>: <summary>` title guide}} |
| `README.md` | {{User/developer instructions, persistence, distribution, controls, versioning, and RAM measurements}} |
| `LICENSE` | {{MIT license}} |
| `GITHUB.md` | {{Branch, PR, tag, and version naming scheme plus GitHub Actions release instructions}} |
| `project.md` | {{This handoff and session-continuity guide}} |

There is also a convenience archive outside the project directory at `{{/path/to/archive.zip}}`. The repository files are the canonical source going forward.

## 4. Runtime architecture

### Browser

`index.html` can run directly in a modern browser with no installation or server. It has no external URLs or runtime dependencies. The simulation runs at **12 ticks per second per speed multiplier**, with 1×, 2×, 4×, and 8× controls. Canvas rendering uses `requestAnimationFrame`.

The browser also supports a compact companion-layout preview. Native window behavior is enabled only when the Electron preload API is present.

### Desktop

The desktop shell uses **Electron 45.2.3** and electron-builder **26.18.0**. Development requires **Node 22.12 or newer**.

Important design choice: lab and companion modes use **one BrowserWindow and one simulation**. Switching modes resizes/reconfigures the same window; it does not launch a second agent that could overwrite the autosave.

Desktop features include:

- 360×480 default companion window
- Draggable companion bar
- Always-on-top pin/unpin
- Full lab restoration
- System tray menu; close/hide sends to tray when tray support exists
- Single-instance lock
- Native window controls
- Native JSON save dialogs
- Persisted window bounds, mode, and pin state
- Context isolation, no renderer Node integration, sandboxed renderer, and blocked new windows

Window state is stored as `window-state.json` under Electron's `userData` directory. `{{PROJECT}}_USER_DATA_DIR` can override that directory for testing.

## 5. Persistence design

There are two distinct portable formats:

1. **Resumable world snapshots (`{{project}}-resumable-world` `v1`)** contain the full simulation, viewport, active entities, and PRNG state.
2. **Portable ontologies (`{{project}}-ontology` `v1`)** export and import the agent's learned mind (`concepts`, `beliefs`, `relationCounts`, `generatedOperators`, `selfSymbol`, `selfGlyph`) into any world seed without overwriting the destination world's seed or consuming PRNG state (also backward-compatible with `v0.01.002` ontology exports).

Autosave details:

- Browser storage key: `{{project}}.world.autosave.v1`
- Snapshot format: `{{project}}-resumable-world`
- Snapshot version: `1`
- Saves every 120 simulation ticks, on pause, after manual perturbations, and on page close/hide
- Startup automatically restores the latest valid autosave
- Includes agent, concepts, memories, beliefs, artifacts, active signals, particles, transcript, speed, running state, viewport dimensions, and PRNG position
- Includes validation and safe failure for malformed imports
- Portable snapshots can be imported in another browser or desktop profile

Browser storage is local to the browser/site and can be deleted by clearing site data. Embedded sandboxed previews may block storage; downloadable snapshots are the fallback. There is no account system or cloud synchronization.

## 6. Commands

### Run from source

Requires Node 22.12+:

```bash
npm install
npm start
```

Optional reduced-overhead mode:

```bash
npm run start:low-memory
```

Equivalent direct flag:

```bash
electron . --low-memory
```

`{{PROJECT}}_LOW_MEMORY=1` is also supported. This mode disables hardware acceleration and selected Chromium background services. It is **not a hard RAM cap**.

### Naming & version checks

```bash
npm test
npm run check:naming
npm run branch:suggest -- feat short-name
npm run version:next
npm run version:set -- v0.02.001
```

### World inspection & memory

```bash
npm run world:inspect -- --seed 424242 --ticks 300 --json
npm run bench:memory
```

### Builds

```bash
npm run dist:win
npm run dist:mac
npm run dist:linux
```

## 7. Versioning

NUL separates four version identifiers so app releases, deterministic rules, saved worlds, and portable ontologies stay clear:

- **App / PR version (`v0.01.003`, SemVer `0.1.3` in `package.json`)** — defined in `src/engine.js` (`APP_VERSION`), displayed in `index.html`, and used across branches, PRs, and release tags.
- **Simulation ruleset (`BOOTSTRAP/0.1`)** — identifies the deterministic symbolic simulation rules.
- **Snapshot format (`nul-resumable-world` `v1`)** — identifies the resumable save schema.
- **Ontology format (`nul-ontology` `v1`)** — identifies the portable agent-mind export/import schema.

Naming conventions (enforced in CI via `.github/workflows/branch-naming.yml` and locally via `npm run check:naming` / `npm test`; full details in `GITHUB.md`):

- **Version-line branches:** `v1`, `v0.01`, `v0.02`, …
- **Working branches (`.xxx` placeholder):** `<type>/v0.01.xxx-<short-name>` (e.g., `feat/v0.01.xxx-artifact-cap`, `fix/v0.01.xxx-tray-restore`, `exp/v0.02.xxx-native-shell`)
- **Pull requests (resolves `.xxx` → `.001`, `.002`, …):** `[v0.01.002] <type>: <short summary>` (or `<type>/v0.01.002-<short-name>`)
- **Quick helpers:** `npm test` · `npm run branch:suggest -- feat short-name` · `npm run version:next` · `npm run version:set -- v0.02.001`

## 8. Test coverage

- Branch classifier: accepts `v<M>.<MM>.xxx` working branches, `v<M>.<MM>` line branches, trunk, and `arena/*`; rejects unformatted names
- PR title validator: requires `.xxx` to resolve to `.001+` and match branch line/type & repo version
- Release tag validator: checks alignment with repo version
- Version sync: `package.json` ↔ `package-lock.json` ↔ `src/engine.js` `APP_VERSION` ↔ `index.html` display elements
- JS syntax integrity: `src/engine.js`, `src/app.js`, `desktop/main.cjs`, `desktop/preload.cjs` parse cleanly
- Seed determinism: same numeric seed produces bit-for-bit identical world state after 1,500 ticks
- Snapshot export → restore → +1 tick and +120 ticks reproduces exact PRNG and agent state
- Snapshot restore scales coordinates proportionally when viewport changes without altering PRNG
- Malformed snapshots are rejected without corrupting or replacing the running world
- Blocked `localStorage` falls back gracefully without throwing during startup or autosave ticks
- Non-perturbing canvas entity inspection (zero PRNG calls or world mutations) and custom numeric seed loading
- Reload artifact deduplication across repeated save/restore cycles
- 100,000-tick (~2.3h at 1×) soak test proving all collections, `usedNames`, and snapshot bytes stay bounded
- Live memory budget check (`npm run bench:memory`) verifying single-process PSS (~28.6–46.7 MB) stays well below 200 MB (< 256 MB ceiling)

## 9. Known limitations and next-generation roadmap (`v0.02.xxx`)

- **The 256 MB RAM requirement is not met by Electron** (use `npm run start:tui`, browser `index.html`, or a future native WebView/Canvas shell when a hard `< 256 MB` standalone desktop binary is needed).
- Cross-platform unsigned Windows (`.exe`), macOS (`.dmg` / `.zip`), and Linux (`.AppImage`) builds are published via GitHub Actions on `v*` tags; no commercial code-signing or Apple notarization certificates are configured yet.
- Browser autosave is origin/profile specific and is not cloud backup.
- In `BOOTSTRAP/0.1` (`v0.01.xxx`), world interactions are still constrained to consuming signals (`±energy`) and combining concept pairs into decorative artifacts on an observer-drawn grid. The planned **`v0.02.xxx` (`SUBSTRATE/0.2`)** line removes that ceiling: agent-authored canvas geometry/substrates, unconstrained physical operators beyond eating (`probe`, `modulate`, `carry`, `bind/catalyze`, `inscribe/anchor`), self-authored `PurposeSeed` + counterfactual `Evaluation` loops, and decoupled ontology modes (`OFF` / `EMERGENT` / `SYMBOLIC`).
- The agent is a constrained symbolic/statistical simulation, not evidence of understanding, consciousness, or general intelligence.

## 10. Recommended next decisions

1. **Resolve the runtime requirement before adding more desktop features.** If 256 MB is a hard ceiling, evaluate a native single-process implementation rather than spending more time on Electron micro-optimizations.
2. **Create recipient-ready releases.** Run the native build workflow, smoke-test each OS artifact, and add signing/notarization for public distribution.
3. **Commit tests.** Preserve the deterministic-save, native-mode, malformed-import, and standalone-package checks as reproducible tests.
4. **Add a memory soak test.** Measure several hours of simulation, artifact growth, save size, and total process PSS before promising a budget.
5. **Keep claims precise.** Do not call source ZIPs standalone installers, do not call low-memory mode a 256 MB cap, and do not describe the simulation as conscious or fully unbounded.

## 11. Guidance for the next assistant/session

- Read this file, `README.md`, and `package.json` before changing anything.
- Do not assume `node_modules`, cached Electron binaries, test browsers, servers, or temporary test scripts survived the session transition.
- The source is self-contained apart from development/build dependencies; runtime simulation code has no package imports.
- Preserve the single-world/single-window architecture and deterministic snapshot behavior.
- Ask before undertaking a native rewrite or producing large platform-specific binaries.
- The user first froze the application code, then explicitly requested GitHub-import preparation. Repository preparation adds no functional application changes. Await their next explicit direction before feature or runtime work.

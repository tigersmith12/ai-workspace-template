# Examples — real tests from real repos

These are **verbatim copies** from your repos. They are examples to copy and adapt, not a runnable suite (they import your project code).

## Node (`node:test`) — from `_NUL`

| File | Pattern |
|---|---|
| `node/naming.test.mjs` | Branch / PR / tag / version-sync + JS syntax integrity |
| `node/simulation.test.mjs` | Seed determinism, snapshot round-trip, malformed rejection, blocked storage, canvas inspection |
| `node/ontology.test.mjs` | Export → import transplant, legacy compat, malformed rejection, DOM handler |
| `node/soak.test.mjs` | Reload deduplication, 100k-tick bounds (concepts, artifacts, memories, snapshot bytes) |
| `node/ui-layout.test.mjs` | Sticky CSS, `100dvh`, standalone HTML parity, `?mode=companion`, `world:inspect` CLI |

All use a zero-dependency `vm` headless harness (`scripts/headless-harness.mjs` in `_NUL`) — no browser, no network.

## Python (`unittest`) — from `pyai` + `fish_on`

| File | Pattern |
|---|---|
| `python/test_agents.py` | Purpose-seed sharing, pre-gating, unsafe-proposal blocking, call limit, disagreement handoff, invalid-result stop, role order |
| `python/test_assistant.py` | Deterministic skills, gate rules, context-in-gate, bounded math |
| `python/test_detector.py` | Relative ROI, exact template match, empty region, too-small region, debounce/hysteresis |

## How to use

1. Copy the file into your `tests/` folder.
2. Fix imports to point at your code.
3. Replace seed numbers, caps, and file paths with yours.
4. Run `npm test` / `python -m unittest discover -s tests -v` until green.

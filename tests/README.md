# Tests — patterns, not just files

This folder is where **your** project's tests live. The template ships with patterns in `../examples/` — copy the ones that fit, delete the rest.

## The 8 patterns (from `_NUL` + `pyai` + `fish_on`)

| # | Pattern | What it proves | Copy from |
|---|---|---|---|
| 1 | **Naming / sync** | Branch, PR title, tag, and version files all agree; JS parses cleanly | `examples/node/naming.test.mjs` |
| 2 | **Determinism** | Same seed → bit-for-bit identical state after N ticks | `examples/node/simulation.test.mjs` |
| 3 | **Snapshot round-trip** | Export → restore → step reproduces exact PRNG + agent state | `examples/node/simulation.test.mjs` |
| 4 | **Malformed rejection** | Bad input throws, running world unchanged (deep-equal) | `examples/node/simulation.test.mjs`, `examples/node/ontology.test.mjs` |
| 5 | **Soak / bounds** | 100k ticks, all caps hold, snapshot < byte budget, no duplicate IDs | `examples/node/soak.test.mjs` |
| 6 | **UI / layout** | Sticky headers, `100dvh`, standalone parity, CLI JSON output | `examples/node/ui-layout.test.mjs` |
| 7 | **Safety gate** | Unsafe request gated before any agent call; unsafe proposal not forwarded | `examples/python/test_agents.py`, `examples/python/test_assistant.py` |
| 8 | **Orchestration** | Call limit, invalid result stops, disagreement handoff, role order | `examples/python/test_agents.py` |

Plus a bonus from `fish_on`: **debounce / hysteresis** (`examples/python/test_detector.py`) — one-frame false detection rejected, one miss insufficient to disappear.

## How to adopt

```bash
# Node project
cp examples/node/naming.test.mjs tests/
cp examples/node/simulation.test.mjs tests/
# ... adapt imports (headless-harness, engine paths) to your project

# Python project
cp examples/python/test_agents.py tests/
cp examples/python/test_assistant.py tests/
```

Then wire your test command:

```json
// package.json
{ "scripts": { "test": "node --test tests/*.test.mjs" } }
```

```bash
# Python
python -m unittest discover -s tests -v
```

## Rules for every test you write

- **Zero-dependency harnesses where possible** (`node:test`, `unittest`, `vm` headless DOM). No network, no credentials.
- **Deterministic seeds.** Never test with `Math.random()` / `time.time()` unseeded.
- **Malformed input must never mutate state.** Snapshot before, attempt bad import, assert deep-equal after.
- **Read-only queries must not consume PRNG.** Inspect → state unchanged.
- **Soak must exceed the cap** in total creations to exercise eviction, then assert live counts ≤ cap.
- **Live model tests are opt-in, skipped by default**, with strict usage limits.
- **Context minimization:** test that only necessary context reaches agents / providers.
- **Agent failures:** test exceptions, timeouts, refusals, ambiguous requests, conflicting results.

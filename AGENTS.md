# AGENTS.md — AI Agent Operating Rules

> **For any AI agent working in this repo.** This file is the contract.
> Read `project.md`, `README.md`, and `plan.md` before changing anything.
> If this file conflicts with `project.md` constraints, stop and ask the user.

---

## 1. Start here (every session)

1. Read `project.md` (handoff), `README.md` (run instructions), and `plan.md` (roadmap + next checkpoint).
2. Check `package.json` / `pyproject.toml` / `requirements.txt` for scripts and test commands.
3. Do **not** assume `node_modules`, venvs, cached binaries, servers, or temp scripts survived the session transition. Re-install / re-run as needed.
4. Preserve the existing architecture unless the user explicitly asks for a rewrite. Ask before undertaking a native rewrite or producing large platform-specific binaries.

## 2. Non-negotiables (preserve unless user explicitly changes direction)

- **Offline / no-LLM constraint** (if the project declares one): zero runtime network calls, zero external models, zero API keys. Logic-only remains the default.
- **Persistence:** reloads / restarts must restore the same running state, not start over. Autosave + portable snapshot both work.
- **Single source of truth:** one simulation / one window / one world. Switching views (lab ↔ companion, desktop ↔ mobile) must not launch a second agent that could overwrite saves.
- **Transparency:** clearly distinguish hard-coded mechanisms from emergent run state. Distinguish source builds from recipient-ready installers. Distinguish "reduced overhead" from a hard cap.
- **No silent training:** scores / evaluations are diagnostics only. Never silently change the rule base, weights, or thresholds from run data.

## 3. Purpose seed (before any execution)

Every request becomes a **one-use symbolic purpose seed** *before* the safety gate runs. Share the same immutable seed with every agent role.

```text
goal:               what the user actually wants
success_criteria:   how you'll know it worked (testable)
constraints:        hard limits (offline, RAM, no network, etc.)
non_goals:          what you will NOT do
exploration_guidance: explore relevant alternatives without forcing tangents
task_type:          arithmetic | conversion | planning | ... (for routing)
```

Rules:
- Create the seed **once**, before the gate. Pass it to the gate and to every agent.
- Include success criteria + constraints in the gate context (so the gate can actually check them).
- Never let agents invent their own purpose. They propose; the manager decides.

## 4. Gate before execution (and gate every proposal)

Four-stage lifecycle (from `pyai`):

1. **Seed** → 2. **Justification gate** → 3. **Anchored execution** → 4. **Operational evaluation**

- The gate checks the request *and* the purpose seed *before* any skill or agent runs.
- **Denied = no partial task output.** Return the denial reason, nothing else.
- Agent outputs are **proposals, not permissions**. Check each proposal with the same policy before forwarding it. Unsafe proposal → stop the workflow, do not forward, do not return its content.
- Agents have **no direct tool / execution access**. Any future tool use must remain behind manager validation.
- Keep safety rules **explicit, auditable, and modest**. Document that they are not comprehensive safety guarantees. Not a substitute for expert review.
- Validate structured results. Malformed result → stop, report "invalid result", zero further calls.

## 5. Determinism & persistence

- Use a **seeded PRNG**. Same seed + same ticks → bit-for-bit identical state. Test it.
- **Snapshot → restore → step** must reproduce exact PRNG and agent state (test +1 tick and +120 ticks).
- Snapshot restore must **scale coordinates** when viewport changes **without altering PRNG**.
- **Malformed snapshots / ontologies / imports are rejected without mutating the running world.** Validate first, then apply. Failed import = world unchanged (deep-equal test).
- Blocked storage (e.g. `localStorage` blocked in sandboxed preview) must **fall back gracefully** — no throw on startup or autosave ticks. Portable snapshot is the fallback.
- Inspection / read-only queries must **not consume PRNG or mutate state**. Test that inspect → state is unchanged.

## 6. Bounded resources (prove it, don't promise it)

- Define explicit caps: `MAX_CONCEPTS`, `MAX_MEMORIES`, `MAX_ARTIFACTS`, `MAX_SIGNALS`, `MAX_LOGS`, `MAX_TRAIL`, snapshot byte budget, RAM ceiling.
- Eviction / pruning must be tested: soak run should **exceed** the cap in total creations to exercise eviction, then assert live counts stay ≤ cap.
- **Soak test:** 100k ticks (or equivalent long run) with periodic perturbations. Assert all collections, name sets, and snapshot bytes stay bounded (e.g. snapshot < 65 KB).
- **Memory budget:** measure live PSS/RSS (`npm run bench:memory` or equivalent). State the number honestly. "Low-memory mode" is **not** a hard cap — say so.
- Reload deduplication: repeated save/restore cycles must never duplicate IDs.

## 7. Orchestration (multi-agent, if used)

- **Bounded manager:** fixed roles, fixed order, `max_calls` limit. No sub-agents, no loops in v1.
- Recommended first workflow: **planner → critic → synthesizer** (3 calls). Critic must identify a gap; synthesizer returns a reviewed result. **Consensus ≠ proof of correctness.**
- **Call limit stops before synthesis** without partial final answer. Report "call limit", zero synthesis calls.
- **Disagreement handoff:** critic disagreement is passed to synthesizer via `prior_results`. Test it.
- **Role order is enforced.** Wrong order → `ValueError`. Test it.
- Start with **simulated agents** (deterministic stand-ins) so tests are repeatable with no quota / credentials. Live model tests are **opt-in, skipped by default**, with strict usage limits.
- No automatic paid fallback. Free tier may be rate-limited or change. Return a clear error or deterministic fallback when the provider is unavailable.

## 8. Testing rules

Run the full suite before every PR. Minimum coverage:

| Pattern | What it proves | Example |
|---|---|---|
| **Naming / sync** | Branch, PR title, tag, and version files all agree | `tests/naming.test.mjs` |
| **Determinism** | Same seed → identical state after N ticks | `tests/simulation.test.mjs` |
| **Snapshot round-trip** | Export → restore → step reproduces PRNG | `tests/simulation.test.mjs` |
| **Malformed rejection** | Bad input throws, world unchanged | `tests/simulation.test.mjs`, `tests/ontology.test.mjs` |
| **Soak / bounds** | 100k ticks, all caps hold, snapshot < budget | `tests/soak.test.mjs` |
| **UI / layout** | Sticky headers, `100dvh`, standalone parity, CLI JSON | `tests/ui-layout.test.mjs` |
| **Safety gate** | Unsafe request gated before any agent call; unsafe proposal not forwarded | `tests/test_agents.py`, `tests/test_assistant.py` |
| **Orchestration** | Call limit, invalid result stops, disagreement handoff, role order | `tests/test_agents.py` |

- Tests use **zero-dependency** harnesses where possible (`node:test`, `unittest`, `vm` headless DOM). No network, no credentials.
- Context minimization: test that only necessary context is sent to agents / providers.
- Test agent exceptions / timeouts / refusals / ambiguous requests / conflicting results.

## 9. Versioning & branches

See `GITHUB.md` for the full scheme. Short version:

- **Version-line branch:** `v<M>.<MM>` (e.g. `v0.01`)
- **Working branch:** `<type>/v<M>.<MM>.xxx-<short-name>` (e.g. `feat/v0.01.xxx-artifact-cap`)
- **PR title:** `[v<M>.<MM>.<PPP>] <type>: <short summary>` (resolves `.xxx` → `.001`, `.002`, …)
- **Types:** `feat | fix | perf | refactor | docs | test | build | chore | release | exp`
- **Version sync:** `package.json` SemVer ↔ `APP_VERSION` display ↔ HTML elements ↔ tags. Checked in CI (`npm run check:naming` / `npm test`).
- **Arena branches** (`arena/<id>-<slug>`) pass CI automatically; carry the resolved version in the PR title.

Bump with `npm run version:next` (or `version:set -- v0.02.001`) *before* opening the next PR.

## 10. Communication

- **Simple, everyday language** (from `DragCalc/replit.md`). No jargon without explanation.
- **Precise claims.** Do not call source ZIPs "standalone installers". Do not call low-memory mode a "256 MB cap". Do not describe a simulation as conscious / fully unbounded / safe unless proven.
- **Honest fallback.** Unknown request → explain supported capabilities, don't fabricate an answer.
- **Document work performed** (from `kobold/gemini.md`): what was built, what was debugged, what remains.

## 11. Before you push

- [ ] `npm test` / `python -m unittest discover -s tests -v` passes
- [ ] `npm run check:naming` passes (version sync + branch/PR rules)
- [ ] No secrets, keys, or tokens committed. Credentials via env / config only.
- [ ] PR title follows `[v<M>.<MM>.<PPP>] <type>: ...`
- [ ] PR template checklist completed (impact & constraints check)
- [ ] Claims in README / docs match measured reality

# Purpose-first, gated workflow

**Inspired by:** `pyai` · **Language:** Python (standard library only)

## What this shows

The request becomes one immutable `Purpose`, which is shared with each agent step. A caller-supplied gate runs before any work and again on every proposal. The workflow has a finite call limit and returns no partial final text when denied, malformed, or stopped by the limit.

## Run the tests

```bash
python -m unittest examples.purpose_gate.test_workflow -v
```

## Reuse when

Several model/provider steps need a shared task definition, explicit policy checks, or a fixed call budget. Replace the example gate with the project's reviewed policy and test it with representative cases.

**Important:** the gate here is an injected hook, not a safety classifier. This orchestration pattern does not guarantee that an agent is safe or correct. Keep tools and side effects behind separately reviewed validation.

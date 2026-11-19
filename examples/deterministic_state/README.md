# Deterministic state and snapshot restore

**Inspired by:** `_NUL` · **Language:** JavaScript (Node.js built-ins only)

## What this shows

A small simulation uses an explicit seeded pseudo-random generator, keeps a bounded history, and captures the generator state in its snapshot. Restoring validates the whole input and prepares a copy before changing live state. The tests check same-seed repeatability, continuation after restore, invalid-input non-mutation, and the history bound.

## Run the tests

From the repository root:

```bash
node --test examples/deterministic_state/world.test.mjs
```

## Reuse when

A feature has state that must be reproducible, saved, or resumed. Use the pattern with your own schema and limits; change the snapshot format/version deliberately when compatibility changes.

This is a teaching example, not a production persistence format. It has no disk I/O, migration system, or concurrency handling.

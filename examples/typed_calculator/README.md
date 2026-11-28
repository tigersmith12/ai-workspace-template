# Typed, validated calculation

**Inspired by:** `DragCalc` · **Language:** TypeScript

## What this shows

A domain rule lives in a small, pure function with typed inputs and explicit boundary validation. UI code can parse fields and display errors separately; tests can exercise the math without rendering a page or starting a server.

## Run the tests

The repository test command uses Node's built-in TypeScript type stripping (Node 22.6+). It checks parsing and runtime behavior, but is not a static type-check; use `tsc --noEmit` in a project that needs compile-time checks.

```bash
node --experimental-strip-types --test examples/typed_calculator/calculator.test.mjs
```

## Reuse when

A form, API, or command needs the same calculation in more than one place. Keep parsing, validation messages, and display formatting at the boundary; keep the calculation itself deterministic and easy to test.

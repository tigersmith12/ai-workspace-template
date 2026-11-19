# API request adapter and bounded job polling

**Inspired by:** `kobold_horde_proxy_jai` · **Language:** Python (standard library only)

## What this shows

A boundary function validates and normalizes an incoming chat-like request into a provider-neutral job. Provider I/O is injected as `submit` and `poll` functions, and polling has a strict attempt limit. Tests use fakes, so they need no endpoint, network access, account, or API key.

## Run the tests

```bash
python -m unittest examples.api_adapter.test_adapter -v
```

## Reuse when

A service translates one API shape into another or a provider returns asynchronous job IDs. Add the real HTTP layer separately: authentication, authorization, HTTPS, request timeouts, rate limits, privacy-safe logging, cancellation, and provider-specific error handling all need project-specific design.

This sample is not a deployable proxy and makes no claim that its validation is sufficient for a public endpoint.

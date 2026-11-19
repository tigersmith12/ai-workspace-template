# Versioned PR workflow

**Inspired by:** `ai-workspace-template` · **Language:** Node.js and GitHub Actions

## What this shows

The repository's own checks are the example: one padded version format maps to SemVer, names are checked, and a PR must target its matching version-line branch. The assigned workspace branch holds all unapproved commits. CI validates the PR but cannot approve or merge it; GitHub branch protection must enforce the owner's review requirement.

## Code to inspect

- [`scripts/check-naming.mjs`](../../scripts/check-naming.mjs) — version parsing, rollover, branch and PR validation.
- [`tests/versioning.test.mjs`](../../tests/versioning.test.mjs) — deterministic tests for valid and invalid names and version rollover.
- [`.github/workflows/branch-naming.yml`](../../.github/workflows/branch-naming.yml) — runs the checks on pushes, pull requests, and version tags.
- [`GITHUB.md`](../../GITHUB.md) — human process and branch-protection setup.

## Try it

```bash
npm run check:naming
npm run branch:suggest -- feat describe-a-change
npm run version:next
```

Review the version-file diff after running a helper. The helper does not create branches, open PRs, approve changes, or merge them.

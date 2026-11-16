// Smoke test for the template repo itself.
// Proves scripts/check-naming.mjs imports cleanly and the branch/PR rules work.
// In a real project, replace this with your own tests/ (see tests/README.md).
import test from 'node:test';
import assert from 'node:assert/strict';

import {
  classifyBranch,
  validatePrTitle,
  validateTag,
  parseAnyVersion,
  formatDisplayVersion
} from '../scripts/check-naming.mjs';

test('version formatting maps SemVer <-> zero-padded v<M>.<MM>.<PPP>', () => {
  assert.equal(formatDisplayVersion(0, 1, 1), '0.01.001');
  assert.equal(formatDisplayVersion(0, 1, 12), '0.01.012');
  const fromDisplay = parseAnyVersion('v0.01.001');
  assert.deepEqual(fromDisplay, {
    major: 0,
    minor: 1,
    patch: 1,
    semver: '0.1.1',
    display: '0.01.001',
    line: 'v0.01'
  });
});

test('branch classifier accepts working, line, trunk, and arena branches', () => {
  for (const branch of [
    'main',
    'v0.01',
    'feat/v0.01.xxx-artifact-cap',
    'fix/v0.01.xxx-tray-restore',
    'arena/9f3da8b6-nul'
  ]) {
    assert.equal(classifyBranch(branch).valid, true, `Expected "${branch}" to be valid`);
  }
  for (const branch of ['my-feature', 'feat/v0.01.xxx-UpperCase', 'unknown/v0.01.xxx-thing']) {
    assert.equal(classifyBranch(branch).valid, false, `Expected "${branch}" to be invalid`);
  }
});

test('PR title validator requires .xxx to resolve to .001+', () => {
  const repoV1 = parseAnyVersion('v0.01.001');
  const workBranch = classifyBranch('build/v0.01.xxx-branch-scheme');
  assert.equal(
    validatePrTitle('[v0.01.xxx] build: unresolved placeholder', workBranch, repoV1).valid,
    false
  );
  assert.equal(
    validatePrTitle('[v0.01.001] build: establish naming scheme', workBranch, repoV1).valid,
    true
  );
});

test('release tag validator checks alignment with repo version', () => {
  const repoV1 = parseAnyVersion('v0.01.001');
  assert.equal(validateTag('v0.01.001', repoV1).valid, true);
  assert.equal(validateTag('v0.01.002', repoV1).valid, false);
});

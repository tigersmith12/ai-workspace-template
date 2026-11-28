import assert from 'node:assert/strict';
import test from 'node:test';
import { advanceParticle } from './animation.js';

test('particle advances by elapsed time and wraps at the bottom', () => {
  const next = advanceParticle({ x: 4, y: 95, speed: 100 }, 0.1, 100);
  // A long frame is capped at 0.05s: 95 + 5 wraps to 0.
  assert.deepEqual(next, { x: 4, y: 0, speed: 100 });
});

test('invalid geometry and timing are rejected', () => {
  assert.throws(() => advanceParticle({ y: 0, speed: 1 }, -1, 100), RangeError);
  assert.throws(() => advanceParticle({ y: 0, speed: 1 }, 0.01, 0), RangeError);
});

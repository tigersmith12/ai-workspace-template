import assert from 'node:assert/strict';
import test from 'node:test';
import { createWorld } from './world.js';

test('the same seed and step count produce identical state', () => {
  const first = createWorld(42);
  const second = createWorld(42);
  first.step(500);
  second.step(500);
  assert.deepEqual(first.snapshot(), second.snapshot());
});

test('restoring a snapshot continues with the same next values', () => {
  const original = createWorld(1234);
  original.step(25);
  const saved = original.snapshot();
  original.step(20);

  const restored = createWorld(0);
  restored.restore(saved);
  restored.step(20);
  assert.deepEqual(restored.snapshot(), original.snapshot());
});

test('bad snapshots are rejected without changing live state', () => {
  const world = createWorld(9);
  world.step(5);
  const before = world.snapshot();
  const invalid = { ...before, randomState: -1 };
  assert.throws(() => world.restore(invalid), /Invalid state snapshot/);
  assert.deepEqual(world.snapshot(), before);
});

test('history stays within its configured bound', () => {
  const world = createWorld(7, 4);
  world.step(10);
  assert.equal(world.snapshot().history.length, 4);
  assert.equal(world.snapshot().history[0].tick, 7);
});

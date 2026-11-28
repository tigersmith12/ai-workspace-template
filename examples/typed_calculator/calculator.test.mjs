import assert from 'node:assert/strict';
import test from 'node:test';
import { calculateSelection } from './calculator.ts';

test('calculates one step and a selected cumulative amount', () => {
  assert.deepEqual(
    calculateSelection({ totalAmount: 120, numberOfSteps: 8, selectedStep: 3 }),
    { amountPerStep: 15, selectedAmount: 45 }
  );
});

test('rejects invalid or out-of-range inputs instead of silently calculating', () => {
  for (const input of [
    { totalAmount: 0, numberOfSteps: 8, selectedStep: 3 },
    { totalAmount: 120, numberOfSteps: 0, selectedStep: 1 },
    { totalAmount: 120, numberOfSteps: 8, selectedStep: 9 },
    { totalAmount: Number.NaN, numberOfSteps: 8, selectedStep: 3 }
  ]) {
    assert.throws(() => calculateSelection(input), RangeError);
  }
});

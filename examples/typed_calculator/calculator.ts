export interface CalculationInput {
  totalAmount: number;
  numberOfSteps: number;
  selectedStep: number;
}

export interface CalculationResult {
  amountPerStep: number;
  selectedAmount: number;
}

/** A pure proportional calculation; keep UI parsing and rendering outside this function. */
export function calculateSelection(input: CalculationInput): CalculationResult {
  const { totalAmount, numberOfSteps, selectedStep } = input;
  if (!Number.isFinite(totalAmount) || totalAmount <= 0) {
    throw new RangeError('totalAmount must be a positive finite number');
  }
  if (!Number.isInteger(numberOfSteps) || numberOfSteps <= 0) {
    throw new RangeError('numberOfSteps must be a positive integer');
  }
  if (!Number.isInteger(selectedStep) || selectedStep < 1 || selectedStep > numberOfSteps) {
    throw new RangeError('selectedStep must be between 1 and numberOfSteps');
  }

  const amountPerStep = totalAmount / numberOfSteps;
  return {
    amountPerStep,
    selectedAmount: amountPerStep * selectedStep
  };
}

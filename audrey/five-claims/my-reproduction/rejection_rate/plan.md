# Rejection rate for one stage

Proposed Python signature `rejection_rate(sparsity: float, beta0: float, gamma: float) -> float`.
The result is the target rejection rate for the stage. The cited statuses below are copied from [the method digest](../../allowed-inputs/method_digest.md). They do not verify the formula chosen here.

## Requirements from the digest

1. Use the sparsity level, parameter β₀ and rate γ to compute a target that decreases as sparsity increases at fixed β₀ and γ. The digest names Equation (12) but omits the equation. [C-DESIGN-AnnealingFunction, PROVEN]
2. Keep the target in [0, 1] for every stage. [A-DESIGN-TargetRejectionRate, explicit]
3. Accept both signs of γ. The digest reports a preference for negative γ on highly sparse data and positive γ on dense data. The caller supplies γ. [A-ANNEALING-Rate-Choice, explicit] [C-EMPIRICAL-AnnealingPreference, SHOWN]
4. Return the target itself. The digest describes a separate calculation that uses it to choose the amount of shrinkage. [C-DESIGN-AdaptiveGravityScheme, PROVEN]

## Illustrative choices for this test

Use `sparsity` equal to the fraction of the original features absent from the current stable set. The digest mentions the stable set in [C-DESIGN-AdaptiveBurstSize, PROVEN]. Relating it to the schedule this way is my assumption. Require `sparsity` and `beta0` in [0, 1], and finite `gamma`. Raise `ValueError` for numeric inputs outside these ranges.

Use this example curve, chosen because it allows either sign of γ and gives a straight line at γ = 0.

    rate = beta0 × (1 − sparsity) / ((1 − sparsity) + exp(gamma) × sparsity)

When `sparsity` is 0, return `beta0`. When it is 1, return 0. For positive γ, multiply both parts of the fraction by exp(−γ) before calculating the ratio to avoid overflow. Multiply the final ratio by `beta0`.

The denominator is at least as large as the numerator of the fraction, so the result stays between 0 and `beta0`. As sparsity rises, the numerator decreases and the added term in the denominator increases. The fraction therefore decreases. When `beta0` is zero, the rate stays zero.

## Tests

Each case represents 8 original features. Fractions of 0, 0.25, 0.5, 0.75 and 1 correspond to 0, 2, 4, 6 and 8 excluded features respectively. Hold `beta0` at 0.8 and `gamma` at 1 while varying that count. At 4 excluded features, also test γ = −1 and γ = 0. Check both bounds of `beta0` at interior sparsity. The cases are deterministic. Use absolute and relative tolerances of 1e−12.

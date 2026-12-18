# Choose the base gravity for one stage

`adaptive_gravity(weights, counts, beta_s) -> float | None`

The *base gravity* is the nonnegative number g₀ in the rule for choosing how much to shrink each weight. The *target rejection rate* βₛ limits the fraction of weights that may become zero. These names and the choice rule come from [C-DESIGN-AdaptiveGravityScheme, PROVEN] in `method_digest.md`. Statuses below are copied from that digest. The choices marked as assumptions are mine and are explained in [gaps.md](gaps.md).

## Requirements

1. Take βₛ as an input for this stage. Require 0 ≤ βₛ ≤ 1, including both endpoints [A-DESIGN-TargetRejectionRate, explicit]. The separate rule for setting βₛ [C-DESIGN-AnnealingFunction, PROVEN] is outside this calculation.
2. Use the information available for each feature [A-DESIGN-InfoQuant, explicit]. Give each update equal weight [A-DESIGN-EqualInfo, implicit] and scale the shrinkage in proportion to how often a feature occurs [A-DESIGN-LinearShrinkageRelation, implicit]. **Assumption.** Take two equal-length sequences. Each entry of `weights` is a signed weight before shrinkage. Its corresponding entry of `counts` is the number of updates in the same group of K updates in which that feature was nonzero. Check that the weights are finite numbers and the counts are nonnegative integers. Raise `ValueError` for invalid entries, unequal lengths, or an invalid βₛ.
3. Compare the empirical truncation probability p̂ₛ(g₀) to βₛ [C-DESIGN-AdaptiveGravityScheme, PROVEN]. **Assumption.** Keep features with a positive count. Compute the fraction of those features satisfying |weight| ≤ g₀ × count, including equality. If there are none with a positive count, return `None` because there is no fraction to compute.
4. Choose the **smallest** g₀ ≥ 0 with p̂ₛ(g₀) ≤ βₛ [C-DESIGN-AdaptiveGravityScheme, PROVEN]. Under step 3, test g₀ = 0 first. Return `0.0` when the inequality holds. Otherwise no larger value can satisfy it, since raising g₀ can only increase or preserve the number of weights meeting the test. **Assumption.** Return `None` if no value satisfies the rule.

## Checks

Use hand-chosen inputs with varying and equal counts, repeated magnitudes, both target endpoints, pre-existing zeros, and features absent from the updates. Include a pair with identical weights and counts and targets just below and exactly at the observed fraction. Check each result against the fraction at zero. Compare numeric results exactly.

# What the permitted files leave open

[The digest](../../allowed-inputs/method_digest.md) is the only source of method details. [The code map](../../allowed-inputs/code-map.md) records no code facts. [The source record](../../allowed-inputs/source.json) identifies the work and its revision. None supplies reference outputs or an implementation of this calculation.

| Missing detail | Choice for this test |
| --- | --- |
| Equation (12) itself is missing from [C-DESIGN-AnnealingFunction, PROVEN]. Monotonicity and the range alone permit many curves. | Use the illustrative fraction in [the plan](plan.md). Its exponential term and the shape of the curve are assumptions. |
| The digest leaves the units and meaning of the sparsity level open. It calls a similar quantity the previous stable set size in a different calculation [C-DESIGN-AdaptiveBurstSize, PROVEN]. | Divide the count of features outside the current stable set by the positive original feature count. The caller supplies the fraction. The function does not choose the stage or infer which features belong to the set. |
| The range requirement [A-DESIGN-TargetRejectionRate, explicit] gives no endpoint values or strictness rule. The digest does not explicitly define the role of β₀. | Interpret β₀ as the target at zero sparsity, restrict it to [0, 1] and set the target to zero at full sparsity. Allow equal rates when β₀ is zero or calculations round to equal values. |
| The preference by data type [C-EMPIRICAL-AnnealingPreference, SHOWN] supplies no scale, bounds, zero case, direction of change with γ, or rule for choosing γ. | Accept any finite γ. At fixed interior sparsity and positive β₀, positive γ lowers the target relative to γ = 0 and negative γ raises it. Treat γ = 0 as a linear decrease. The caller selects γ independently of the supplied stage fraction. |
| No calling convention, invalid input behavior, precision, or comparison tolerance is specified. | Use three scalar numbers, one Python float result, explicit checks for numeric inputs outside the chosen ranges, and the tolerances in the plan. Very large magnitudes of γ may round the rate to 0 or β₀. |

These tests can check the stated constraints and the chosen calculation. Agreement with Equation (12) requires independent evidence. No performance or initialization claim marked ASSERTED in the digest is used.

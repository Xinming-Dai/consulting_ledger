# Shrinking weights at a supplied threshold

`C-DESIGN-SoftThresholding` · 8 cases · 6 matched · 0 differed · 2 unscored

| What failed or was unclear | What went wrong | Ledger ID | Likely cause |
|---|---|---|---|
| Formula omitted | The writer supplied the weight reduction rule from general knowledge. | `C-DESIGN-SoftThresholding` | missing from the ledger |
| Two unreachable thresholds | An amount outside the range of absolute weights cannot be obtained by passing a rate to the R helper. | `C-DESIGN-SoftThresholding` | different convention |

**Partly reproducible.** The digest names soft thresholding but omits the formula. The reconstruction used the usual rule from general knowledge. For each weight, reduce its absolute value by the supplied amount, stop at zero and preserve the sign. That agrees with [Ma and Zheng, Equation (5)](https://arxiv.org/pdf/1604.06498#page=7).

The authors’ [hinge function](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L7-L17) and [logistic function](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_logistic.R#L6-L16) take a rejection rate. They sort the absolute weights and select a threshold at the corresponding position, interpolating between adjacent values under [R’s default quantile rule, type 7](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html). I converted each requested amount back to a rate, then verified that the original R statement produced the requested amount before comparing outputs. I kept the weight vector unchanged.

| Case | Result | What the case tests |
|---|---|---|
| `mixed_signs` | Match | Both signs, a zero and a common amount of 0.5 |
| `exact_boundaries` | Match | Weights of ±1.25 become zero at 1.25 |
| `zero_amount` | Match | No reduction |
| `all_below_threshold` | — | Amount 2 exceeds the largest absolute weight, 1.5 |
| `near_both_boundaries` | Match | Weights just inside and outside ±1 |
| `different_amounts_for_equal_weights` | — | All absolute weights equal 2, so R can choose only 2 |
| `mixed_signs_and_amounts` | Match | A separate rate per weight works in the R helper. The training code supplies a single rate. |
| `repeated_common_amount` | Match | A repeated amount is equivalent to a single rate |

**Separate check.** Supplying the amounts directly to the final arithmetic statement in each R helper gave the same outputs in all eight cases. The two extra cases remain outside the frozen score. [All inputs and adjusted weights](values.json)

**Ledger change.** Add Equation (5) to `C-DESIGN-SoftThresholding` and distinguish the supplied amounts from how the R helper picks them. Specify that one call updates all supplied weights and that the training loop controls timing. `A-DESIGN-L1Reg` and `A-DESIGN-LinearShrinkageRelation` do not specify the conversion from a rate. The formula is **missing from the ledger**, and the amount-versus-rate input is a **different convention**.

[Function report](report.md) · [All five claims](../../report.md)

# Choosing a threshold for a target rate

`C-DESIGN-AdaptiveGravityScheme` · 10 cases · 0 matched · 5 differed · 5 unscored

| What failed or was unclear | What went wrong | Ledger ID | Likely cause |
|---|---|---|---|
| Five different base values | The summary asks for the smallest value while its own source quotation asks for an upper bound. The printed rule raises a further mathematical problem. | `C-DESIGN-AdaptiveGravityScheme` | ledger wrong |
| Five inputs without comparable units | The R helper chooses one amount without separate feature counts. The frozen calculation requires a positive common count to convert units. | `C-DESIGN-AdaptiveGravityScheme` | different convention |

**Insufficient.** The digest’s “smallest” rule, the paper’s printed equation and the R implementation imply three different calculations.

- The frozen function counted how many eligible weights would be zero after shrinkage. Raising the threshold cannot lower that fraction. Under the digest’s smallest-value rule the result is therefore zero if feasible, or no solution. No eligible observations also give no result.
- [Equation (11) and the formula below it](https://arxiv.org/pdf/1604.06498#page=16) use changes in weights across earlier groups of updates. They count the fraction whose absolute change divided by the positive update count is **greater** than the proposed threshold. The equation asks for the least upper bound of qualifying thresholds. For any finite, nonempty collection, every threshold at or above the largest ratio gives a fraction of zero. All larger values qualify as well. **As printed, there is no finite upper bound.** With ratios 1 and 2, thresholds 2 and 100 both give zero. [Example calculation](after-the-freeze.py)
- The [hinge](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L7-L17) and [logistic](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_logistic.R#L6-L16) functions choose an amount from the magnitudes of the current weights. Neither returns a separate base value. The frozen function defines an amount as the base value times the count. Only when all counts are equal and positive did I divide the R amount by that common count to compare units. This tests the implied base value, without claiming that R implements Equation (11).

| Case | Frozen base | R amount | R amount ÷ common count | Result |
|---|---:|---:|---:|---|
| `mixed_signs_and_counts` | 0 | 0.9 | — | Unequal counts |
| `equal_counts` | 0 | 0.9 | 0.45 | Differs |
| `tied_magnitudes` | 0 | 0.875 | 0.875 | Differs |
| `zero_target` | 0 | 10⁻¹⁴ | 3.33 × 10⁻¹⁵ | Differs under exact comparison |
| `unit_target_all_zero` | 0 | 0 | — | Unequal counts |
| `exactly_at_target` | 0 | 0.15 | 0.075 | Differs |
| `target_too_low` | No solution | 0.144 | 0.072 | Differs |
| `zero_weight_absent` | 0 | 0.144 | — | A count is zero |
| `nonzero_weight_absent` | No solution | 0.15 | — | A count is zero |
| `all_absent` | No data | 0.1 | — | All counts are zero |

**Ledger change.** In `C-DESIGN-AdaptiveGravityScheme`, the ledger’s own quotation uses the upper bound while the summary says smallest. **The ledger summary is wrong.** Flag the unbounded printed rule separately and seek clarification before recommending a finite formula. Under `A-DESIGN-InfoQuant`, `A-DESIGN-EqualInfo` and `A-DESIGN-LinearShrinkageRelation`, specify the observations, count units, treatment of zero counts, ties and missing data. These are **missing from the ledger**. A separate calculation of [R’s default quantile](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html) agreed with the ten raw R amounts. [Full values](values.json)

[Function report](report.md) · [All five claims](../../report.md)

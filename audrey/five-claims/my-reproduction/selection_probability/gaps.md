# What the supplied materials leave open

[The digest](../../allowed-inputs/method_digest.md) [C-DESIGN-ModifiedSelectionProbability, PROVEN] says carried-over truncation counts and indicators enter the estimate. It supplies neither equation (16) nor the unmodified formula. [The code map](../../allowed-inputs/code-map.md) contains no code facts. [The source record](../../allowed-inputs/source.json) identifies the work and revision only.

| Missing detail | Choice used in this illustration |
| --- | --- |
| What counts as a truncation for one feature? | Count each occasion on which its weight is considered for truncation, whether or not that weight changes. Exclude occasions on which the feature is skipped. The caller decides which occasions qualify. |
| What does an indicator measure, and when? | Use one if the weight is nonzero immediately after the occasion and zero if it is zero. Sum these values in advance. The digest does not specify whether the indicator records retention, removal, eligibility or a different event. |
| Which data survive a stage boundary? | The caller provides earlier totals that exclude the current stage. Include all supplied history once. Assume no minimum count, expiry, discount or reset inside this function. The digest gives no rule for deciding what to carry or when to discard it. |
| How are the counts combined? | Divide the sum of selected counts by the sum of opportunities. This gives equal weight to each observation. For example, one selection in one current opportunity and one in three earlier opportunities give 2/4. Giving each stage equal weight would give 2/3. The supplied statement cannot distinguish those rules. |
| How do multiple runs contribute? | If counts cover several runs, use their sums. The digest discusses multiple runs [C-DESIGN-ParallelVarianceReduction, PROVEN] without specifying how to weight them. |
| What if observations are missing? | Missing history defaults to two zeros. With history only, return its observed fraction. With no observations at all the fraction is undefined. I use 0.0 to make a numeric comparison possible. This value conveys no evidence about selection and is indistinguishable from observing only zeros. |
| What does the caller supply and receive? | Use four ordinary integer counts for one feature and return a single floating-point number. Reject negative counts, impossible totals and non-integer inputs. The digest gives no data format, error policy or precision target. |

The separate entry on improved estimation with accumulated counters [C-DESIGN-AccumulatedCounterImprovement, ASSERTED] is listed as unestablished. It cannot justify a formula, the meanings of particular counter symbols or a claim of improvement. No accuracy or convergence conclusion follows from testing this illustration.

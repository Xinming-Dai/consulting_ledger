# What the five attempts tell us to change

[Combined report](report.md) · [45 case outcomes](cases.md) · [Final ledger used for review](review/ledger.yaml)

Ma and Zheng, [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3) · [Authors’ R code, commit c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d)

The [method digest](allowed-inputs/method_digest.md) was the only description of the method used to write the five functions. An omission from the digest sometimes appears in a quotation in the full ledger. The practical fix is then to carry that detail through to the digest. The evidence labels are those of the original kit.

The original attempt counts are fixed. Extra checks explain discrepancies and never replace the original outcomes. A dash denotes an unavailable comparison. Numbers in tables are rounded for readability. [Full numerical values](results.json) include every input and additional calculation.

## 1. Updates between weight reductions

[`C-DESIGN-AdaptiveBurstSize`](my-reproduction/adaptive_burst_size/report.md) · 9 cases · 0 matched · 0 differed · 9 unscored

A **burst** is the group of updates between successive reductions of the weights, as defined by Ma and Zheng on [page 7](https://arxiv.org/pdf/1604.06498#page=7). The question here is how many updates to schedule in one such group.

### Suggested replacement for `C-DESIGN-AdaptiveBurstSize`

Let `K0` be the initial number of updates per burst, `p` the original number of features, and `m` the number retained after the preceding stage. In [§5, pages 24–25](https://arxiv.org/pdf/1604.06498#page=24), the paper defines the retained fraction as `m / p`. It gives the following rule for positive `m`.

> Multiply `K0` by the natural logarithm of `1 / (alpha × (m / p))`, then round up to a whole number.

In the [repository at c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d), the starting value is `K0`. The R functions recalculate the count only when at least one feature has been removed at the end of a stage. Their expression is equivalent to the rule above with the paper’s `alpha` fixed at 0.5. The R variable that plays this role is `Theta`. The separate R variable named `alpha` is set to 0.0003 and never enters this calculation. If no feature is removed, the assignment does not run.

Replace the ledger’s reference to “Equation (24)” with the unnumbered formula immediately after equation (16) in §5. Page 24 is the page number. Record this as a design choice. The cited paragraph gives a formula and an argument for using it, without proving the particular schedule.

### Case results

The [original scoring run](my-reproduction/adaptive_burst_size/score.json) has no denominator. None of the nine frozen cases contains `p`. The checker prefixes any exception in the comparison code with “the authors' code failed”. Here the expression needs an input that the frozen function cannot supply. The separate test of the complete training functions is described below.

The following columns show **additional tests after the freeze**. I ran the original R statements from both files. They agreed on each row. The last three columns use assumed original feature counts, never used for the frozen score. “Minimum” uses `p = m + 1`. “Half” and “Tenth” mean that half or one tenth of the original features remain.

| Frozen case | K0 | Frozen alpha | m | Frozen output | R minimum | R half | R tenth |
|---|---:|---:|---:|---:|---:|---:|---:|
| one_feature | 10 | 1 | 1 | 7 | 14 | 14 | 30 |
| nine_features | 10 | 1 | 9 | 23 | 8 | 14 | 30 |
| same_product | 10 | 0.5 | 2 | 7 | 11 | 14 | 30 |
| below_half | 5 | 0.64 | 1 | 2 | 7 | 7 | 15 |
| above_half | 5 | 0.65 | 1 | 3 | 7 | 7 | 15 |
| empty_set | 10 | 1 | 0 | 0 | — | — | — |
| small_positive | 2 | 0.125 | 1 | 1 | 3 | 3 | 6 |
| tiny_alpha | 10 | 10⁻¹⁸ | 1 | 1 | 14 | 14 | 30 |
| large_set | 25 | 0.01 | 100,000 | 173 | 18 | 35 | 75 |

**Why a minimum exists.** If any feature was removed, the original count must be at least one larger than the retained count. Holding the retained count fixed, increasing the original count can only increase the R result or leave it unchanged. The smallest possible result therefore occurs at `p = m + 1`. For example, retaining two features requires at least three originally. With `K0 = 10` the R minimum is 11. The frozen answer of 7 cannot be obtained by choosing a different original count.

Six frozen answers fall below that minimum. The other two positive cases can coincide numerically. For `nine_features`, choosing `p = 42` gives 23. For `large_set`, choosing `p = 50,000,000` gives 173. These synthetic counts were selected to demonstrate possible agreement. There is no evidence that either count was intended by the frozen inputs. With zero retained features and `p = 4`, both R expressions returned positive infinity. No finite update is established for that case.

The [corrected copy](my-reproduction/adaptive_burst_size/after-the-freeze.py) used the paper’s rule with 0.5. It matched both R expressions on all 16 comparisons in the last two columns. These are eight sets of inputs evaluated at two retained fractions, with repeated starting sizes. The original Python function matched neither column for any of the eight rows. See the [recorded values](my-reproduction/adaptive_burst_size/diagnostics.json). These are checks of the isolated calculation only. In particular, R can drop a matrix dimension when one column is selected.

### What to change in the ledger

| What failed or was unclear | What the evidence shows | Ledger item | Likely cause |
|---|---|---|---|
| All nine cases lacked the original count | Replace the raw count with a fraction, include the original count as an input and correct the expression and source location. | `C-DESIGN-AdaptiveBurstSize` | ledger wrong |
| Six outputs below the minimum and two possible coincidences | The ledger makes the value increase as the retained count grows. The paper and R have the reverse dependence for fixed original size. | `C-DESIGN-AdaptiveBurstSize` | ledger wrong |
| Whole updates, including `below_half` and `above_half` | The freeze chose nearest-integer rounding and a minimum of one. The authors round up, with no separate minimum in the expression. R uses the natural logarithm. | `C-DESIGN-AdaptiveBurstSize` | missing from the ledger |
| `small_positive`, `tiny_alpha` and all varying values of alpha | Preserve the paper’s positive tuning parameter. Record the fixed 0.5 in R and distinguish it from the unused variable with the same name as the paper’s parameter. | `A-DESIGN-AlphaPositive` | missing from the ledger |
| `empty_set` | The frozen value of zero does not follow from the published rule. Specify what the caller should do when no feature survives. | `C-DESIGN-AdaptiveBurstSize` | ledger unclear |
| First stage, later stages without removal, and number of bursts | Document the initial value, the condition for updating it and the separate parameter `nK` for bursts per stage. The update count is per burst. | `C-DESIGN-AdaptiveBurstSize`, `A-DESIGN-EqualInfo` | missing from the ledger |
| Data types and errors | Python’s restrictions on integers, finite inputs, booleans and invalid values were local choices. Specify the mathematical domain separately. | `C-DESIGN-AdaptiveBurstSize`, `A-DESIGN-AlphaPositive` | different convention |
| Behavior across stages | The corrected expression explains why bursts can lengthen as features are removed. No convergence claim was tested. | `C-DESIGN-AdaptiveBurstFasterConvergence` | ledger unclear |

### Source checks

The R functions set the constants and starting values in [hinge lines 73–109](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L73-L109) and [logistic lines 74–112](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L74-L112). The update appears in [hinge lines 221–237](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L221-L237) and [logistic lines 216–232](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L216-L232). R documents [the default logarithm](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Log.html) and [rounding up](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Round.html). Python documents [log1p](https://docs.python.org/3/library/math.html#math.log1p) and [round](https://docs.python.org/3/library/functions.html#round).

**Separate check of the complete R functions.** On a fixed 12-row, four-column example, both programs attempted to read a named field from a plain numeric vector. See the [return value](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L7-L17) and its use in [hinge line 160](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L159-L161) and [logistic line 162](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L161-L162). Both stopped before the update. This issue is independent of the missing input. I left the functions intact and [ran their original update statements](my-reproduction/adaptive_burst_size/read_update.R) in isolation.

## 2. Shrinking weights at a supplied threshold

[`C-DESIGN-SoftThresholding`](my-reproduction/soft_threshold/report.md) · 8 cases · 6 matched · 0 differed · 2 unscored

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

**Separate check.** Supplying the amounts directly to the final arithmetic statement in each R helper gave the same outputs in all eight cases. The two extra cases remain outside the frozen score. [All inputs and adjusted weights](my-reproduction/soft_threshold/values.json)

**Ledger change.** Add Equation (5) to `C-DESIGN-SoftThresholding` and distinguish the supplied amounts from how the R helper picks them. Specify that one call updates all supplied weights and that the training loop controls timing. `A-DESIGN-L1Reg` and `A-DESIGN-LinearShrinkageRelation` do not specify the conversion from a rate. The formula is **missing from the ledger**, and the amount-versus-rate input is a **different convention**.

## 3. Changing the rejection rate

[`C-DESIGN-AnnealingFunction`](my-reproduction/rejection_rate/report.md) · 9 cases · 2 matched · 6 differed · 1 unscored

| What failed or was unclear | What went wrong | Ledger ID | Likely cause |
|---|---|---|---|
| Six finite differences | The digest names Equation (12) but provides neither branch. The chosen curve differs from the authors’ calculation. | `C-DESIGN-AnnealingFunction` | missing from the ledger |
| Zero or negative rates | The zero-γ branch gives an undefined R result. One finite endpoint is below zero. The printed and implemented rules differ. | `A-DESIGN-TargetRejectionRate` | different convention |

**Insufficient.** The digest gives no equation for the curve. The frozen writer chose one decreasing curve using the fraction excluded. The cases start with eight features. The comparison converted that fraction to a retained count for the original [hinge](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L42-L50) and [logistic](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_logistic.R#L41-L49) functions. The last numeric column independently evaluates [Equation (12)](https://arxiv.org/pdf/1604.06498#page=17) with the printed definition of the retained fraction.

| Case | Retained | Initial rate | γ | Frozen | Both R files | Printed Eq. (12) | R result |
|---|---:|---:|---:|---:|---:|---:|---|
| `excluded_0` | 8 | 0.8 | 1 | 0.8000 | 0.8000 | 0.0000 | Match |
| `excluded_2` | 6 | 0.8 | 1 | 0.4197 | 0.5311 | 0.1572 | Differs |
| `excluded_4` | 4 | 0.8 | 1 | 0.2152 | 0.3013 | 0.3381 | Differs |
| `excluded_6` | 2 | 0.8 | 1 | 0.0874 | 0.1020 | 0.5495 | Differs |
| `excluded_8` | 0 | 0.8 | 1 | 0.0000 | −0.0736 | 0.8000 | Differs |
| `gamma_negative` | 4 | 0.8 | −1 | 0.5848 | 0.4680 | 0.4680 | Differs |
| `gamma_zero` | 4 | 0.8 | 0 | 0.4000 | Undefined | 0.4000 | — |
| `beta0_zero` | 6 | 0 | −1 | 0.0000 | 0.0000 | 0.0000 | Match |
| `beta0_one` | 2 | 1 | −1 | 0.4754 | 0.3219 | 0.8074 | Differs |

**What explains the misses.** The frozen curve differs from both published branches. The R code also differs from the paper. For a positive γ, R uses the excluded fraction where the printed equation uses the retained fraction. R multiplies only the first term by the initial rate. The printed equation multiplies both terms. For a negative γ, R uses the retained fraction inside the logarithm where the paper uses the excluded fraction. At γ = 0, R divides zero by zero. The paper specifies a linear rule. The negative R result when all features are excluded is finite, so it counted as a mismatch. It falls outside the stated probability range. This is a test of the helper at its endpoint, not evidence that training reaches that state.

**Ledger change.** Replace the ellipsis in `C-DESIGN-AnnealingFunction` with the two printed branches and define the fraction and its direction. Cite §3.3. Add a separate implementation note under `A-DESIGN-TargetRejectionRate` on the zero and negative outputs. `A-ANNEALING-Rate-Choice` describes empirical preferences for the sign of γ without determining a curve. The exact formula is **missing from the ledger**, and the paper and code use **different conventions**. The [later Python translation](my-reproduction/rejection_rate/after-the-freeze.py) matched all eight finite R results and identified the undefined case. [Full values](my-reproduction/rejection_rate/values.json)

## 4. Choosing a threshold for a target rate

[`C-DESIGN-AdaptiveGravityScheme`](my-reproduction/adaptive_gravity/report.md) · 10 cases · 0 matched · 5 differed · 5 unscored

| What failed or was unclear | What went wrong | Ledger ID | Likely cause |
|---|---|---|---|
| Five different base values | The summary asks for the smallest value while its own source quotation asks for an upper bound. The printed rule raises a further mathematical problem. | `C-DESIGN-AdaptiveGravityScheme` | ledger wrong |
| Five inputs without comparable units | The R helper chooses one amount without separate feature counts. The frozen calculation requires a positive common count to convert units. | `C-DESIGN-AdaptiveGravityScheme` | different convention |

**Insufficient.** The digest’s “smallest” rule, the paper’s printed equation and the R implementation imply three different calculations.

- The frozen function counted how many eligible weights would be zero after shrinkage. Raising the threshold cannot lower that fraction. Under the digest’s smallest-value rule the result is therefore zero if feasible, or no solution. No eligible observations also give no result.
- [Equation (11) and the formula below it](https://arxiv.org/pdf/1604.06498#page=16) use changes in weights across earlier groups of updates. They count the fraction whose absolute change divided by the positive update count is **greater** than the proposed threshold. The equation asks for the least upper bound of qualifying thresholds. For any finite, nonempty collection, every threshold at or above the largest ratio gives a fraction of zero. All larger values qualify as well. **As printed, there is no finite upper bound.** With ratios 1 and 2, thresholds 2 and 100 both give zero. [Example calculation](my-reproduction/adaptive_gravity/after-the-freeze.py)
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

**Ledger change.** In `C-DESIGN-AdaptiveGravityScheme`, the ledger’s own quotation uses the upper bound while the summary says smallest. **The ledger summary is wrong.** Flag the unbounded printed rule separately and seek clarification before recommending a finite formula. Under `A-DESIGN-InfoQuant`, `A-DESIGN-EqualInfo` and `A-DESIGN-LinearShrinkageRelation`, specify the observations, count units, treatment of zero counts, ties and missing data. These are **missing from the ledger**. A separate calculation of [R’s default quantile](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html) agreed with the ten raw R amounts. [Full values](my-reproduction/adaptive_gravity/values.json)

## 5. Selection with and without earlier observations

[`C-DESIGN-ModifiedSelectionProbability`](my-reproduction/selection_probability/report.md) · 9 cases · 3 matched · 0 differed · 6 unscored

| What failed or was unclear | What went wrong | Ledger ID | Likely cause |
|---|---|---|---|
| Five cases using history | The digest omits the cutoff and reset conditions, and the R calculation has no separate input for earlier opportunities. | `C-DESIGN-ModifiedSelectionProbability` | missing from the ledger |
| No observations | The digest gives no fallback. The frozen function supplies zero. The printed rule gives one. R has no positive denominator. | `C-DESIGN-ModifiedSelectionProbability` | ledger unclear |

**Only the one-stage fraction was comparable.** The frozen rule pooled all supplied successes and opportunities. Both R files count provisional zero weights, then divide by the scheduled number of updates. I took one minus that fraction for a single stage with all scheduled updates counted. See the [hinge count](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L147-L156) and [decision](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L214-L233), and the [logistic count](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_logistic.R#L147-L157) and [decision](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_logistic.R#L210-L228). R resets the rejection tally when features are removed. It has no separate input for previous opportunities or the paper’s rule for deciding which earlier counts to reuse.

The last two columns are **illustrations** of [Equation (16)](https://arxiv.org/pdf/1604.06498#page=24), using cutoffs of 0 and 4 chosen after freezing. I interpreted the denominator as feature-specific and assumed one eligible update per counted group. I used the printed indicator for nonzero weights, although the adjacent prose describes zero weights. The “Earlier” column shows selections out of opportunities before testing whether to carry them forward.

| Case | Current | Earlier | Frozen | Both R files | Eq. (16), cutoff 0 | Eq. (16), cutoff 4 |
|---|---:|---:|---:|---:|---:|---:|
| `current_only` | 2/5 | None | 0.4 | 0.4 | 0.4 | 0.4 |
| `earlier_none_selected` | 2/5 | 0/3 | 0.25 | — | 0.4 | 0.25 |
| `earlier_all_selected` | 2/5 | 3/3 | 0.625 | — | 0.4 | 0.625 |
| `both_stages_mixed` | 2/5 | 3/4 | 0.5556 | — | 0.4 | 0.4 |
| `one_current_observation` | 1/1 | 1/3 | 0.5 | — | 1 | 1 |
| `earlier_only` | None | 2/3 | 0.6667 | — | 1 | 1 |
| `never_selected` | 0/4 | None | 0 | 0 | 0 | 1 |
| `always_selected` | 4/4 | None | 1 | 1 | 1 | 1 |
| `no_observations` | None | None | 0 | — | 1 | 1 |

**Ledger change.** Expand `C-DESIGN-ModifiedSelectionProbability` with both strict comparisons. Include earlier totals only if their previous count is **below** the cutoff. Divide only if the updated count is **above** it. Otherwise return 1, including when there are no observations. Document the competing descriptions of the indicator and the difference between counted updates and groups. These details are **missing or unclear in the ledger**. The three matches do not establish `C-DESIGN-AccumulatedCounterImprovement` or `C-DESIGN-ParallelVarianceReduction`. [Illustrative implementation](my-reproduction/selection_probability/after-the-freeze.py) · [Full values](my-reproduction/selection_probability/values.json)

# Corrections to the burst size entry

A **burst** is the group of updates between successive reductions of the weights, as defined by Ma and Zheng on [page 7](https://arxiv.org/pdf/1604.06498#page=7). The question here is how many updates to schedule in one such group.

## Suggested replacement for `C-DESIGN-AdaptiveBurstSize`

Let `K0` be the initial number of updates per burst, `p` the original number of features, and `m` the number retained after the preceding stage. In [§5, pages 24–25](https://arxiv.org/pdf/1604.06498#page=24), the paper defines the retained fraction as `m / p`. It gives the following rule for positive `m`.

> Multiply `K0` by the natural logarithm of `1 / (alpha × (m / p))`, then round up to a whole number.

In the [repository at c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d), the starting value is `K0`. The R functions recalculate the count only when at least one feature has been removed at the end of a stage. Their expression is equivalent to the rule above with the paper’s `alpha` fixed at 0.5. The R variable that plays this role is `Theta`. The separate R variable named `alpha` is set to 0.0003 and never enters this calculation. If no feature is removed, the assignment does not run.

Replace the ledger’s reference to “Equation (24)” with the unnumbered formula immediately after equation (16) in §5. Page 24 is the page number. Record this as a design choice. The cited paragraph gives a formula and an argument for using it, without proving the particular schedule.

## Case results

The [original scoring run](score.json) has no denominator. None of the nine frozen cases contains `p`. The checker prefixes any exception in the comparison code with “the authors' code failed”. Here the expression needs an input that the frozen function cannot supply. The separate test of the complete training functions is described below.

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

The [corrected copy](after-the-freeze.py) used the paper’s rule with 0.5. It matched both R expressions on all 16 comparisons in the last two columns. These are eight sets of inputs evaluated at two retained fractions, with repeated starting sizes. The original Python function matched neither column for any of the eight rows. See the [recorded values](diagnostics.json). These are checks of the isolated calculation only. In particular, R can drop a matrix dimension when one column is selected.

## What to change in the ledger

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

## Source checks

The R functions set the constants and starting values in [hinge lines 73–109](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L73-L109) and [logistic lines 74–112](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L74-L112). The update appears in [hinge lines 221–237](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L221-L237) and [logistic lines 216–232](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L216-L232). R documents [the default logarithm](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Log.html) and [rounding up](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Round.html). Python documents [log1p](https://docs.python.org/3/library/math.html#math.log1p) and [round](https://docs.python.org/3/library/functions.html#round).

**Separate check of the complete R functions.** On a fixed 12-row, four-column example, both programs attempted to read a named field from a plain numeric vector. See the [return value](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L7-L17) and its use in [hinge line 160](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L159-L161) and [logistic line 162](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L161-L162). Both stopped before the update. This issue is independent of the missing input. I left the functions intact and [ran their original update statements](read_update.R) in isolation.

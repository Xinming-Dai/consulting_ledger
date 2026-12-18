# Do Audrey’s and Mia’s reproduction reports agree?

**Yes, where they address the same questions.** Both reports identify the same missing calculation, reach the same correction for the number of updates between weight reductions, and describe the same difference between the paper and the training code. Their original scores cover different tasks. Mia’s report gives no second test of most of Audrey’s five functions.

I verified that the ledger accompanying each report is identical to its counterpart in the [earlier comparison](ledger-comparison.md). I compared [Audrey’s five-claim feedback](five-claims/ledger-feedback.md) with Mia’s `my-reproduction/informative_truncate/ledger-feedback.md`. Both refer to Ma and Zheng’s [paper](https://arxiv.org/abs/1604.06498v3) and the [same release of the R code](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d).

## What happens on the same inputs?

Mia’s function calculates how much to subtract from each weight, then moves each weight toward zero by that amount. Audrey’s closest function starts with the amounts already supplied. Both reports say the short method descriptions omitted the second step’s formula. Both writers supplied it from prior knowledge, consistent with [Equation (5)](https://arxiv.org/pdf/1604.06498v3#page=7).

I took all ten examples from Mia’s original test file and supplied Audrey’s function with the amounts Mia used, calculated as `eta × g0 × count` for each feature. **The two Python functions agreed exactly on all 271 weights.** This tests the arithmetic once the amounts are fixed. It leaves open how to choose those amounts and whether the method reduces bias.

Mia’s first example shows why the distinction matters. Two weights both start at 0.50. Counts of 8 and 1 give reductions of 0.08 and 0.01. Both functions return **0.42 and 0.49**. Applying one common reduction would keep the two weights equal.

### Why the original scores differ

| Original comparison | Matched | Differed | Unscored | Why some cases were unscored |
|---|---:|---:|---:|---|
| Audrey’s weight reduction test | 6 | 0 | 2 | The [R function](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L7-L17) takes a rate. Two requested amounts were outside the range it could produce for the given weights. |
| Mia’s count-based reduction test | 5 | 0 | 5 | Mia’s `reference.py`, lines 25–36, stopped before calling R whenever the reductions differed across features. |

**One correction to Mia’s feedback.** The [separate R function Mia used](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/truncated_grad_logistic.R#L7-L21) accepts a separate reduction for each weight. When I supplied those amounts directly, it matched all ten examples within Mia’s original tolerances. The largest absolute difference was 4.44 × 10⁻¹⁶. This follow-up leaves both original scores unchanged.

Mia’s broader observation still holds. [Algorithm 2](https://arxiv.org/pdf/1604.06498v3#page=11) scales reductions by each feature’s count. The released [training code](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L144-L161) passes one rate to a function that chooses a common reduction from the current absolute weights. Supplying the amounts ourselves bypasses this difference.

## How the findings map to the two ledgers

| Question | What the two reviews establish |
|---|---|
| How many updates occur between reductions? | **Same correction despite different errors.** Audrey’s `C-DESIGN-AdaptiveBurstSize` gives `K₀ log(1 + αd)`. Mia’s `C-DESIGN-ADAPTIVE_BURST_SIZE` gives `K₀ log(1/α)^d`. Both say `PROVEN`. Both reviews recover the [§5 rule](https://arxiv.org/pdf/1604.06498v3#page=24) for a positive retained fraction `d`. Round `K₀ log(1/(αd))` up to a whole number. Both identify [0.5 in R](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L221-L235). Only Audrey tested the corrected rule numerically, with [16 matches in 16 follow-up comparisons](five-claims/my-reproduction/adaptive_burst_size/diagnostics.json). The nine original cases lacked the original feature count. |
| Why does one review say “ledger wrong” while the other says “faithful”? | **Different claims.** Mia’s `C-DESIGN-INFO_TRUNCATION_REDUCES_BIAS` preserves the paper’s instruction to multiply a base amount by each feature’s count. Audrey’s `C-DESIGN-AdaptiveGravityScheme` concerns how to choose that base amount. Its summary says “smallest” while [Equation (11)](https://arxiv.org/pdf/1604.06498v3#page=16) specifies a least upper bound. Mia’s `C-DESIGN-ADAPTIVE_GRAVITY` preserves that distinction. Mia did not test the choice of base amount. |
| How does the rejection rate change? | **Unequal coverage.** Mia left the equation number open. The [PDF shows Equation (12)](https://arxiv.org/pdf/1604.06498v3#page=17). Only Audrey compared the calculation with R. |
| When should earlier observations count toward selection? | **No second test.** Audrey examined the rule in [Equation (16)](https://arxiv.org/pdf/1604.06498v3#page=24). Mia’s counts concern how often a feature appears within one group of updates. |

Both reviews also illustrate why “missing from the ledger” needs care. Mia’s full ledger gives the counting rule in `A-IMPLICIT-COUNTER_ACCURACY`. Audrey’s full ledger quotes the fallback value of 1 in `C-DESIGN-ModifiedSelectionProbability`. Both details disappear from the short descriptions used to write the functions. In these instances the information was lost during summarization.

## What this says about repeatability

The clearest evidence of consistency is that both reviews recovered the same update rule from two differently incorrect entries. The clearest warning is that both original ledgers confidently labeled those entries `PROVEN`. Checking the paper and code caught a shared weakness. With only one calculation tested in common and the same sources available to both reviewers, an overall agreement percentage would overstate what these reports establish.

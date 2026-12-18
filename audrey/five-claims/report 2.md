# Could the ledger reproduce five parts of the algorithm?

**Two calculations were partly reproducible.** Given a threshold, the reconstruction reduced the weights correctly. Given counts for one stage, it recovered the fraction of times a feature survived. The attempts did not establish how to choose the threshold, change the rejection rate, schedule the next group of updates, or carry observations between stages.

I compared five reconstructions from the [method digest](allowed-inputs/method_digest.md) of Ma and Zheng’s [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3) with the authors’ [R code at commit c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d). Both R files agreed wherever a comparison was possible.

## Results before any corrections

| Ledger claim | Matched | Differed | Unscored | What the attempt established |
|---|---:|---:|---:|---|
| [C-DESIGN-AdaptiveBurstSize](my-reproduction/adaptive_burst_size/report.md) | 0 | 0 | 9 | **Insufficient.** The inputs omitted the original number of features. No score is available. |
| [C-DESIGN-SoftThresholding](my-reproduction/soft_threshold/report.md) | 6 | 0 | 2 | **Partial.** The rule for shrinking weights matched in every comparable case. The writer supplied the formula from general knowledge. |
| [C-DESIGN-AnnealingFunction](my-reproduction/rejection_rate/report.md) | 2 | 6 | 1 | **Insufficient.** Only the starting value and a zero initial rate matched. |
| [C-DESIGN-AdaptiveGravityScheme](my-reproduction/adaptive_gravity/report.md) | 0 | 5 | 5 | **Insufficient.** All five comparisons with equal positive counts differed. |
| [C-DESIGN-ModifiedSelectionProbability](my-reproduction/selection_probability/report.md) | 3 | 0 | 6 | **Partial.** All matches used one stage. No case with earlier observations could be scored. |
| **45 cases** | **11** | **11** | **23** | **22 cases had comparable outputs.** |

A case was unscored if the inputs could not be aligned or R returned an undefined result. The case counts describe these particular tests. They do not estimate what fraction of the paper or all 43 ledger claims can be reproduced.

## Why the distinction matters

Starting with 10 updates and retaining two features, the frozen rule gave **7** updates at a tuning value of 0.5. Both [R calculations](my-reproduction/authors-code/lib/stsgd_algorithm_hinge.R) gave **14** if four features were available originally and **30** if twenty were available. A corrected copy using [the paper’s formula](https://arxiv.org/pdf/1604.06498#page=24) matched 16 additional comparisons. Those results are separate from the frozen score.

## Scope

Each function had one attempt. Isolated writers used only three kit files. The reviewer had opened two additional summaries and knew the authors’ code before the last four attempts. Prior model exposure to the paper is possible. Both full training routines stopped at `trunc$v_new` on a small example. These tests cover individual calculations. No published performance figure was tested.

[All 45 cases](cases.md) · [Detailed findings and ledger corrections](ledger-feedback.md) · [Files and rerun instructions](README.md)

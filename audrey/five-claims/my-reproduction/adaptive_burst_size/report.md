# How many updates come before the next weight reduction?

**The ledger was insufficient.** All nine [frozen cases](score.json) were unscored. Each omitted the original number of features, which the authors’ calculation needs. This leaves no match percentage.

## Why the missing number matters

Start with 10 updates and retain two features. Use 0.5 for the paper’s tuning parameter. The [frozen function](implementation.py) sees identical inputs in these two examples.

| Original features | Retained | Frozen function | Both R files |
|---:|---:|---:|---:|
| 4 | 2 | 7 | 14 |
| 20 | 2 | 7 | 30 |

The ledger uses the **number** retained inside `log(1 + alpha × count)`. The authors use the **fraction** retained, take the logarithm of `1 / (0.5 × fraction)`, multiply by the starting size and round up. As features are removed, these rules move in opposite directions before rounding. See Ma and Zheng, [*Stabilized Sparse Online Learning for Sparse Data*, §5, pp. 24–25](https://arxiv.org/pdf/1604.06498#page=24), and the [hinge](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L221-L237) and [logistic](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L216-L232) functions at `c80b634`.

## What the extra tests established

Six of eight nonempty cases fell below the smallest possible R result after removal. With no features left, the R expression gave infinity. A [corrected copy](after-the-freeze.py) agreed with both R expressions in 16 of 16 checks with the missing input supplied. These checks were designed after the freeze.

Both complete R routines stopped earlier at `trunc$v_new` on a small test. I ran their original update statements separately. [Ledger feedback](ledger-feedback.md) details the fixes to `C-DESIGN-AdaptiveBurstSize` and `A-DESIGN-AlphaPositive`.

**Scope.** One function, one frozen attempt. A separate agent wrote it blind to the paper and code, using only the permitted kit files. I had opened two extra kit summaries before isolating that work. The model may have encountered the paper in training. No published performance figure was tested.

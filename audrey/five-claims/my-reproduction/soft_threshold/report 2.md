# Shrinking weights at a supplied threshold

`C-DESIGN-SoftThresholding` · 8 cases · 6 matched · 0 differed · 2 unscored

Ma and Zheng, [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3) · [Authors’ R code, commit c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d)

**Partly reproducible.** All six comparable outputs matched. The digest names the operation and leaves out the formula. The writer supplied the common rule from general knowledge, reducing each absolute weight by its threshold and stopping at zero. This agrees with [Equation (5)](https://arxiv.org/pdf/1604.06498#page=7).

The R functions take rates. The comparison found rates giving the requested thresholds on the unchanged weights. Five comparable cases used one rate. The sixth used a vector of rates accepted by the helper, although the training routines supply just one. Two cases requested amounts outside the range of the weight magnitudes and could not be scored.

**Separate check.** The final R calculation agreed in all eight cases with the amounts supplied directly. This isolates the arithmetic from threshold selection. Add the formula to the claim and document the distinction between an amount and a rate.

**Scope.** One isolated writer, one frozen attempt, no published performance value. The reviewer had seen the R source in the earlier attempt. Prior model exposure is possible.

[Plan](plan.md) · [Assumptions](gaps.md) · [Frozen code](implementation.py) · [Cases](cases.py) · [Score](score.json) · [Ledger feedback](ledger-feedback.md)

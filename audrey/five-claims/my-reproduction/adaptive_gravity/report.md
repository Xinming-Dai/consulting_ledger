# Choosing a threshold for a target rate

`C-DESIGN-AdaptiveGravityScheme` · 10 cases · 0 matched · 5 differed · 5 unscored

Ma and Zheng, [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3) · [Authors’ R code, commit c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d)

**Insufficient.** All five comparable outputs differed. The frozen function multiplied a base value by each feature’s count. The R helper used a common amount. In the five cases with equal positive counts I divided the R amount by that count. The other five cases lacked a common positive count. The original exact comparison treated 0 and 3.33 × 10⁻¹⁵ as different.

The digest asks for the smallest qualifying threshold. [Equation (11)](https://arxiv.org/pdf/1604.06498#page=16) asks for a least upper bound. For a finite nonempty set of eligible observations, the printed fraction is zero at every threshold above the largest ratio, so there is no finite upper bound. R instead takes a [quantile](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html) of current weight magnitudes.

**Separate check.** A later translation agreed with all ten raw R amounts. The ledger should document the discrepancy and identify which rule the reader should implement. The intended interpretation of the printed condition remains unresolved.

**Scope.** One isolated writer, one frozen attempt, no published performance value. The reviewer had seen the R source in the earlier attempt. Prior model exposure is possible.

[Plan](plan.md) · [Assumptions](gaps.md) · [Frozen code](implementation.py) · [Cases](cases.py) · [Score](score.json) · [Ledger feedback](ledger-feedback.md)

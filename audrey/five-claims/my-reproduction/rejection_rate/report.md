# Changing the rejection rate

`C-DESIGN-AnnealingFunction` · 9 cases · 2 matched · 6 differed · 1 unscored

Ma and Zheng, [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3) · [Authors’ R code, commit c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d)

**Insufficient.** Only two of eight comparable cases matched, the starting value and a zero initial rate. The digest omits the curve. The writer chose one illustrative curve consistent with the description. Six finite outputs differed. At γ = 0, both R functions divided zero by zero, leaving one case unscored.

With half the original features retained, an initial rate of 0.8 and γ = 1, the frozen function gave 0.2152, the R code gave 0.3013 and the [printed Equation (12)](https://arxiv.org/pdf/1604.06498#page=17) gave 0.3381.

**Separate check.** A Python translation of the R rule recovered all eight finite values and its undefined result. Record which fraction the paper and code use, the placement of the initial rate in the positive branch, and how to handle zero and invalid rates. Review `A-DESIGN-TargetRejectionRate` alongside the claim.

**Scope.** One isolated writer, one frozen attempt, no published performance value. The reviewer had seen the R source in the earlier attempt. Prior model exposure is possible.

[Plan](plan.md) · [Assumptions](gaps.md) · [Frozen code](implementation.py) · [Cases](cases.py) · [Score](score.json) · [Ledger feedback](ledger-feedback.md)

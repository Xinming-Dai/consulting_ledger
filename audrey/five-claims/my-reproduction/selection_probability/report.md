# Selection with and without earlier observations

`C-DESIGN-ModifiedSelectionProbability` · 9 cases · 3 matched · 0 differed · 6 unscored

Ma and Zheng, [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3) · [Authors’ R code, commit c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d)

**Partly reproducible for a single stage.** All three cases with observations from one stage matched. I converted the authors’ fraction of rejections to the fraction retained, assuming every scheduled step offered a chance to select the feature. Five cases with earlier observations had no corresponding R input. The remaining case had no observations.

The digest says earlier counts matter. It omits the two strict comparisons in [Equation (16)](https://arxiv.org/pdf/1604.06498#page=24). The writer used all earlier counts and returned zero without data. The printed rule returns one when there are too few observations.

**Separate check.** For two selections in five current trials and zero in three earlier trials, the frozen result was 0.25. The printed rule yields 0.4 with a cutoff of zero and 0.25 with a cutoff of four under the interpretation documented in the feedback. Add both boundary conditions and define which events are counted. The carry rule remains unverified against R.

**Scope.** One isolated writer, one frozen attempt, no published performance value. The reviewer had seen the R source in the earlier attempt. Prior model exposure is possible.

[Plan](plan.md) · [Assumptions](gaps.md) · [Frozen code](implementation.py) · [Cases](cases.py) · [Score](score.json) · [Ledger feedback](ledger-feedback.md)

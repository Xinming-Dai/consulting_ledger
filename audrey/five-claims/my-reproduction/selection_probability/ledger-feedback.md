# Selection with and without earlier observations

`C-DESIGN-ModifiedSelectionProbability` · 9 cases · 3 matched · 0 differed · 6 unscored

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

**Ledger change.** Expand `C-DESIGN-ModifiedSelectionProbability` with both strict comparisons. Include earlier totals only if their previous count is **below** the cutoff. Divide only if the updated count is **above** it. Otherwise return 1, including when there are no observations. Document the competing descriptions of the indicator and the difference between counted updates and groups. These details are **missing or unclear in the ledger**. The three matches do not establish `C-DESIGN-AccumulatedCounterImprovement` or `C-DESIGN-ParallelVarianceReduction`. [Illustrative implementation](after-the-freeze.py) · [Full values](values.json)

[Function report](report.md) · [All five claims](../../report.md)

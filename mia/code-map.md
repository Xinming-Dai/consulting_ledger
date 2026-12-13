# Code map: released implementation and reproduction audit

**Paper:** *Stabilized Sparse Online Learning for Sparse Data*  
**Released code:** `TZstats-Columbia/StablizedTruncatedSGD-YTM`, commit `c80b634`

This map records code facts discovered during the reproduction. It replaces the generated placeholder that stated no code facts had been recorded.

| Location | Observed behavior | Relevance |
|---|---|---|
| `my-reproduction/authors-code/lib/stsgd_algorithm_hinge.R:7–16` | `soft_truncate_operator(v, rej_rate)` takes the `rej_rate` quantile of `abs(v)` and applies that one threshold to all coordinates. | This is quantile-based, not per-feature `g0 × counter` informative truncation. |
| `.../stsgd_algorithm_hinge.R:134, 148, 163, 187` | The code accumulates `b_nz_val` from `abs(x_t)`, converts it to a binary indicator, and sums it across chains. | Counters/indicators are used for selection statistics, not as coordinate-specific shrinkage amounts. |
| `.../stsgd_algorithm_hinge.R:151, 159` | Both interim and final truncation call `soft_truncate_operator(..., beta_t)`. | Confirms the final threshold is based on rejection rate rather than a vector of feature counters. |
| `.../stsgd_algorithm_hinge.R:159–161` | The original code accesses `trunc$v_new`, although the operator returns a vector. | Causes a runtime failure. `my-reproduction/dexter-run/stsgd_algorithm_hinge.patched.R:159–161` makes the minimal copied-file repair. |
| `.../stsgd_algorithm_hinge.R:234` | Updates burst size with `ceiling(K_0 * log(p / (Theta * d_var)))`. | Supports the corrected logarithmic burst-size form in `ERRATUM.md`, not the formula printed in the generated ledger. |
| `my-reproduction/authors-code/lib/truncated_grad_logistic.R:7–21` | `soft_truncate_operator2(v, a)` applies one scalar gravity `a` to every coordinate. | This matches only uniform-counter special cases of the Python informative-truncation check. |
| `.../stsgd_algorithm_hinge.R:268–274` | Sets `test_error_final <- min(test_err_tbl)` and returns it as the final score. | Uses test-set selection across bursts/chains; the reproduction also reports a final-burst alternative. |

## Consequence for the ledger

The generated ledger accurately points toward the paper's informative-truncation idea, but it lacks code facts needed to warn a user that the released implementation differs. See `ERRATUM.md` for the reviewed correction and `my-reproduction/informative_truncate/ledger-feedback.md` for the detailed comparison.

# Dexter run of the authors' example (hinge loss, 50 seeds)

Run by `run_dexter.R` (a separate driver; the authors' files are untouched). Output: `results_dexter_hinge_50seeds.csv`, `run_log.txt`. Took about 6 minutes of compute on a laptop (about 7.6 seconds per seed). No run failed.

## Results (mean over 50 seeds, SD in parentheses)

| Method | Test error % (ours) | Paper Table 2 | Nonzero % (ours) | Paper Table 3 |
|---|---|---|---|---|
| Standard SGD | 19.92 (1.71) | 7.77 (0.96) | 48.59 (1.57) | 29.46 (0.35) |
| Truncated gradient | 18.19 (1.75) | 8.37 (0.91) | 54.19 (1.19) | 14.74 (0.82) |
| Stabilized truncated SGD, authors' rule (min over bursts and chains) | 12.00 (1.09) | 6.58 (0.57) | 1.00 (0.09) | 1.98 (0.15) |
| Stabilized truncated SGD, last burst (mean over chains) | 14.76 (1.15) | n/a | 1.00 (0.09) | n/a |

## What reproduces and what does not
- **Direction reproduces:** the stabilized method is far sparser (1% vs about 50% nonzero) and has the lowest test error of the three.
- **Absolute numbers do not:** baselines are much worse than the paper's (error about 18-20% vs 8%), and the stabilized error is about twice the paper's. Truncated gradient is not sparser than SGD here (54% vs 49%), unlike the paper (15% vs 29%).
- **Likely reasons (not tested):** the repo's data is `dat_dexter_scale` with 7,751 features, while the paper's Table 1 says 20,000 (its Figure 1 caption says 10,000). Learning rate and other settings for the baselines were tuned in the paper and are not given in the repo's `main.R`; I used values from `main.R` (SGD eta 0.1, 20 epochs; TG eta 0.01, gravity 0.001, K=5, 60 epochs; stabilized: nK 5, 20 epochs, beta_0 0.8, gamma -9, K_0 20, pi_0 0.85, 4 chains). `main.R` differs from the paper (paper: beta_0 0.7, K=5, 16 threads).

## Problems found in the released code (all handled outside the authors' files)
1. `main.R` does not run as written: `setwd("~/StabilizedTruncatedSGD")`, `./codes/` vs `lib/`, data path `./data/dexter/dat_dexter.RData` vs `data/dat_dexter_scale.RData`, a typo `y_validffob`, a missing `)` in a `save(` call, and `standard_sgd_hinge` called without its `par_list`.
2. `stsgd_algorithm_hinge.R:160` (and logistic :162) uses `trunc$v_new` on a plain vector, which errors. Fixed in `stsgd_algorithm_hinge.patched.R` (one line). The logistic version also uses an undefined `v_old` (line 240); not run.
3. Final-value rules differ by method: for stabilized SGD, `test_err_final <- min(test_err_tbl)` takes the best test error over all bursts and chains, which selects on the test set and is optimistic (12.00% vs 14.76% for the last burst). For SGD and truncated gradient, `test_err[i_last]` with `i_last <- sum(!is.na(num_var))` can index an NA (truncated gradient returned NA), so the driver takes the last non-NA value.
4. The released stabilized code does not implement g = g0·k̃ (see `../informative_truncate/ledger-feedback.md`).

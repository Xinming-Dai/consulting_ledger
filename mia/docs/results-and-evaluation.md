# Results and evaluation

## Function-level result

The frozen `informative_truncate` test has 10 cases. Five cases match the closest authors' operator. These cases use uniform gravity or zero gravity.

Five cases are **not scored**. The released code cannot express a separate gravity for each feature. This result shows an implementation mismatch. It does not show that the five unscored cases pass or fail.

The function is intentionally narrow. It checks one soft-threshold rule for one burst. It does not implement stability selection, counter accumulation, adaptive gravity, rejection-rate annealing, or the complete online algorithm.

## Dexter result: 50 seeds

| Method | Mean reported test error | Mean nonzero weights | Mean final-burst test error |
|---|---:|---:|---:|
| Standard SGD | 19.92% | 48.59% | 19.92% |
| Truncated gradient | 18.19% | 54.19% | 18.19% |
| Stabilized truncated SGD | 12.00% | 1.00% | 14.76% |

The row-level evidence is `mia/my-reproduction/dexter-run/results_dexter_hinge_50seeds.csv`. The result file has 150 rows. The project calculates the means from these rows.

## What reproduced

The qualitative ordering reproduced. Stabilized truncated SGD was the sparsest method. It also had the lowest reported test error of the three methods.

This result supports the paper's broad empirical claim for the supplied data.

## What did not reproduce

The absolute values differ from the paper. The paper reports test errors of 7.77%, 8.37%, and 6.58% for standard SGD, truncated gradient, and stabilized SGD. This run reports 19.92%, 18.19%, and 12.00%.

This run also does not reproduce the paper's baseline sparsity pattern. Truncated gradient is less sparse than standard SGD in this run. It has 54.19% nonzero weights, compared with 48.59% for standard SGD.

## Interpretation limits

- The bundled Dexter data has a different feature count from the data in the paper's table.
- The released example settings differ from the settings reported in the paper.
- The stabilized “best” metric selects a result by using the test set.
- The project did not run the logistic path because it has a separate issue.
- The function-level check cannot show that the released code implements the paper-level informative-truncation rule.

The result is a qualitative reproduction with documented limits. It does not establish the paper's exact benchmark values.

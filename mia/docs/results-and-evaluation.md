# Results and evaluation

## Function-level result

The frozen `informative_truncate` test has 10 cases. Five cases match the closest authors' operator; all are uniform-gravity or zero-gravity special cases. Five per-feature cases are **not scored** because the released code cannot express a counter-specific gravity. This is evidence of an implementation mismatch, not evidence that the five unscored cases pass or fail.

The function was intentionally narrow. It checks a soft-threshold interpretation of one burst; it does not implement stability selection, counter accumulation across stages, adaptive gravity, rejection-rate annealing, or the full online algorithm.

## Dexter result: 50 seeds

| Method | Mean reported test error | Mean nonzero weights | Mean final-burst test error |
|---|---:|---:|---:|
| Standard SGD | 19.92% | 48.59% | 19.92% |
| Truncated gradient | 18.19% | 54.19% | 18.19% |
| Stabilized truncated SGD | 12.00% | 1.00% | 14.76% |

The row-level evidence is `mia/my-reproduction/dexter-run/results_dexter_hinge_50seeds.csv`. The means are directly computed from its 150 rows.

## What reproduced

The qualitative ordering reproduced: stabilized truncated SGD was the sparsest method and had the lowest reported test error of the three methods. This supports the paper's broad empirical claim in the supplied-data setting.

## What did not reproduce

The absolute values differ materially from the paper. The paper reports 7.77%, 8.37%, and 6.58% test error for standard SGD, truncated gradient, and stabilized SGD, respectively; this run reports 19.92%, 18.19%, and 12.00%. It also fails to reproduce the paper's baseline sparsity pattern: truncated gradient is less sparse than standard SGD here (54.19% versus 48.59%).

## Interpretation limits

- The bundled Dexter data has a different feature count from the paper's table.
- The released example settings differ from the paper's reported settings.
- The stabilized “best” metric selects on the test set.
- The logistic path was not run because it contains a separate issue, and the function-level check cannot establish that the full released code implements paper-level informative truncation.

The appropriate conclusion is qualitative reproduction with documented limitations—not validation of the paper's exact benchmark results.

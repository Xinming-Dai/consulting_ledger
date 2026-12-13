# Reproduction instructions

## Checks

This project has two checks:

1. `mia/my-reproduction/informative_truncate/` tests one paper-level interpretation of informative truncation. It compares the function only with code that can express the same rule.
2. `mia/my-reproduction/dexter-run/` runs the hinge-loss Dexter example for 50 seeds.

Initialize the pinned authors' code after you clone the repository:

```sh
git submodule update --init --recursive
```

## Observed environment

The inspected environment contains:

- R 4.5.0
- R package `Matrix` 1.7.3
- Python 3.13.7
- NumPy 2.4.6

The R driver loads `Matrix`. The Python check requires NumPy. Record different versions when you run the checks again.

## Function-level check

```sh
cd mia/my-reproduction/informative_truncate
python3 run_cases.py
```

Expected output: **5 matches, 5 not scored, 0 failures**.

The five matches use zero gravity or uniform counters. The released code can express these cases with one gravity value. The other five cases require per-feature gravity. The released code has no such operator.

`frozen.json` records hashes for the frozen function and test cases. `score.json` records the original score.

## Dexter experiment

```sh
cd mia/my-reproduction/dexter-run
Rscript run_dexter.R 1 50 results_dexter_hinge_50seeds-rerun.csv
```

The driver loads `dat_dexter_scale.RData`. It runs seeds 1 through 50. It writes one row for each seed and method.

The driver uses these settings from `run_dexter.R`:

- Standard SGD uses 20 epochs and learning rate 0.1.
- Truncated gradient uses 60 epochs, `K = 5`, learning rate 0.01, and gravity 0.001.
- Stabilized truncated SGD uses 5 stages and 20 epochs. It uses `beta_0 = 0.8`, `gamma = -9`, `K_0 = 20`, `pi_0 = 0.85`, and 4 chains.

The recorded run took about six minutes on a laptop. The CSV records the time for each seed and method.

`stsgd_algorithm_hinge.patched.R` is a copied file. It changes `trunc$v_new` to `as.vector(trunc)`. The function already returns a vector. The project keeps the authors' file unchanged.

## Metric rules and limits

For standard SGD and truncated gradient, the driver uses the last result that is not `NA`.

For stabilized SGD, the driver records two values:

- The authors' rule selects the lowest test error over all bursts and chains.
- The alternative rule calculates the mean test error across chains at the last burst.

The first rule selects by using the test set. Do not treat it as an unbiased final performance estimate. See `results-and-evaluation.md` and `../ERRATUM.md`.

# Reproduction instructions

## Contents

Two checks are included:

1. **Function-level check:** `mia/my-reproduction/informative_truncate/` tests a paper-level interpretation of informative truncation against the portion of the released code that can be represented.
2. **Experiment-level check:** `mia/my-reproduction/dexter-run/` runs the hinge-loss Dexter example over 50 seeds.

After cloning the shared repository, initialize the pinned authors' code before running either check:

```sh
git submodule update --init --recursive
```

## Observed environment

The environment inspected for this repository contains:

- R 4.5.0
- R package `Matrix` 1.7.3
- Python 3.13.7
- NumPy 2.4.6

The R driver only explicitly loads `Matrix`. The Python check requires NumPy. Record any different versions used for a fresh rerun in the pull request or release notes.

## Function-level check

```sh
cd mia/my-reproduction/informative_truncate
python3 run_cases.py
```

Expected summary: **5 matches, 5 not scored, 0 failures**. The five matches are zero-gravity or uniform-counter cases, which can be expressed by a single gravity. The five `not scored` cases require per-feature gravity and the released code does not have such an operator.

`frozen.json` records SHA-256 hashes of the frozen implementation and cases. `score.json` records the original scored outcome.

## Dexter experiment

```sh
cd mia/my-reproduction/dexter-run
Rscript run_dexter.R 1 50 results_dexter_hinge_50seeds-rerun.csv
```

The driver loads the bundled `dat_dexter_scale.RData`, runs seeds 1 through 50, and writes one row per seed/method. It uses the example-style settings in `run_dexter.R`:

- standard SGD: 20 epochs, learning rate 0.1;
- truncated gradient: 60 epochs, `K = 5`, learning rate 0.01, gravity 0.001;
- stabilized method: 5 stages, 20 epochs, `beta_0 = 0.8`, `gamma = -9`, `K_0 = 20`, `pi_0 = 0.85`, and 4 chains.

The recorded run took about six minutes on a laptop; per-seed timing is stored in the CSV. A copied file, `stsgd_algorithm_hinge.patched.R`, changes only the erroneous `trunc$v_new` access to `as.vector(trunc)` because the function already returns a vector. The original authors' file is retained unchanged.

## Metric rules and limitations

For standard SGD and truncated gradient, the driver uses the last non-NA result. For stabilized SGD it records both:

- the authors' rule: minimum test error over all bursts/chains;
- an alternative: mean test error across chains at the last burst.

The first rule selects using the test set and should not be interpreted as an unbiased final performance estimate. See `docs/results-and-evaluation.md` and `ERRATUM.md`.

# How the Dexter run was conducted

[Results and rerun instructions](README.md) · [R driver](run_dexter.R) · [Run environment](results/environment.txt)

## What the ledger led us to test

Audrey’s [ledger entry `C-EMPIRICAL-ImprovedPerformance`](https://github.com/Xinming-Dai/consulting_ledger/blob/5ad8658/audrey/transfer-kit/ledger.yaml#L181-L193) says that the stabilized method improves prediction accuracy and produces a sparser model. This rerun asks whether the stabilized method has both a lower mean classification error and a smaller mean share of nonzero weights than two alternatives on Dexter. These are the Dexter rows for hinge loss in [Table 2](https://arxiv.org/pdf/1604.06498v3#page=30) and [Table 3](https://arxiv.org/pdf/1604.06498v3#page=31) of Ma and Zheng (2016), *Stabilized Sparse Online Learning for Sparse Data*.

The ledger cites Figure 3 for this claim. The tables give the numerical comparisons needed here. We restricted the test to one dataset, one loss function and three of the five methods. A count of nonzero weights cannot establish whether the same features were selected across runs. That separate question appears in [Table 4](https://arxiv.org/pdf/1604.06498v3#page=34).

## Provenance and scope

Audrey requested a fresh execution following [Mia’s experiment](https://github.com/Xinming-Dai/consulting_ledger/tree/5ad8658/mia/my-reproduction/dexter-run) after the original five function checks and the joint comparison. Mia’s settings, repair and results were known in advance. This is a check of computational repeatability with a separately written driver. It cannot measure how two agents would design the experiment independently.

ChatGPT (Codex) inspected the source, wrote the R scripts and documentation, ran the experiment, and checked the outputs. The driver reads only the four verified input files and its local checksum list. It does not import Mia’s driver, patched file or results. Two pilot seeds were checked against Mia’s output before the complete run. Both were computed again in the 50-seed run. The separate analysis script compares the completed results against Mia’s CSV.

## Data and sampling

The [authors’ release at c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d) contains the scaled Dexter text classification data in `data/dat_dexter_scale.RData`. The driver verifies the input files against [their SHA-256 checksums](inputs.sha256) before loading the data or running the R code.

- `X_train` and `y_train` contain 300 examples. `X_valid` and `y_valid` contain another 300. Each set has 150 examples per class and 7,751 feature columns.
- The evaluation set is the authors’ validation split. Fields named `test_err` retain the terminology of their code. No additional test set was used.
- The split stays fixed across seeds 1 through 50. The released routines draw training rows with replacement for the initial sequence. Stabilized training uses four chains, each with its own [seed calculation](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L24-L39). Some chain seeds overlap across runs. Reported standard deviations describe the observed variation across seeds.
- [Table 1](https://arxiv.org/pdf/1604.06498v3#page=27) lists 20,000 Dexter features. The [experimental settings](https://arxiv.org/pdf/1604.06498v3#page=29) include 16 chains, an initial rejection rate of 0.7 and groups of five updates. The released example uses different settings. The experiment cannot isolate the cause of the differences from the published scores.

## Training settings

The script calls the authors’ functions directly. It uses the released file locations, passes both label vectors and supplies the missing list of standard SGD parameters. The [example script](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/main.R#L27-L130) is not run. Its hinge-loss call to standard stochastic gradient descent (SGD) omits that list. The values below follow Mia’s driver, including the standard SGD settings also found in the example’s logistic section.

| Method | Settings passed to the R function |
|---|---|
| [Standard SGD](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/standard_sgd_hinge.R) | `n_epoch = 20`, `eta = 0.1` |
| [Truncated gradient](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/truncated_grad_hinge.R) | `n_epoch = 60`, `K = 5`, `eta = 0.01`, `gravity = 0.001` |
| [Stabilized truncated SGD](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L52-L109) | `n_epoch = 20`, `nK = 5`, `beta_0 = 0.8`, `gamma = -9`, `theta = 0.02`, `K_0 = 20`, `pi_0 = 0.85`, `n_chain = 4` |

The stabilized routine groups five bursts of updates into a stage and starts with 20 updates per burst. It ignores the supplied lowercase `theta` and sets uppercase `Theta` to 0.5 internally. The driver preserves this behavior.

### One repair to the authors’ functions

The [thresholding function](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L7-L17) returns a numeric vector. [Line 160](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L159-L161) tries to read a named field from it and stops. The driver changes this one line in memory.

```diff
- v_trunc <- as.vector(trunc$v_new)
+ v_trunc <- as.vector(trunc)
```

[The repair check](check_fix.R) reproduces the error and verifies on a small example that the replacement preserves every value returned by the helper. See the [observed output](results/repair_check.txt). No source file was overwritten.

## How to read the data

[results.csv](results/results.csv) contains one row per seed and method. Percentages use 300 evaluation examples and 7,751 original features as the denominators. The code counts predictions with a signed margin of zero or less as errors, including ties. Smaller percentages mean fewer errors or fewer nonzero weights.

| Columns | Meaning |
|---|---|
| `test_err_pct`, `nonzero_pct` | For each baseline, the last nonmissing values. For stabilized SGD, the [separate minima](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L268-L275) across all bursts and chains. |
| `test_err_last_pct`, `nonzero_last_pct` | The same baseline values and the average across four chains at the last burst for stabilized SGD. This is an average of four scores, not a prediction from an ensemble. |
| `secs`, `note` | Elapsed seconds per fit and a reserved notes field. The driver stops on failed fits. Timing varies by machine. |

[stabilized_checkpoints.csv](results/stabilized_checkpoints.csv) records the number of classification errors and nonzero weights for every seed, burst and chain. [analyze.R](analyze.R) reconstructs all four stabilized scores from those counts. For the baselines the driver checks the reported outcomes against each final weight vector directly. The analysis gives equal weight to every seed and reports sample standard deviations.

Selecting a minimum on the evaluation set favors low errors. The final-burst comparison avoids selecting a burst or chain by that score. It uses the same evaluation data. The difference between the two summaries is descriptive and does not estimate performance on unseen data.

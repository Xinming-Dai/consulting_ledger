# Audrey’s Dexter experiment

**This rerun reproduced Mia’s numerical results exactly.** Across 50 seeds and three methods, all [600 recorded outcome values](analysis/verification.txt) matched. The stabilized method had the lowest mean classification error and used the smallest share of features among the three tested. Its mean error was **12.00%**, compared with **6.58%** in [Ma and Zheng’s Table 2](https://arxiv.org/pdf/1604.06498v3#page=30).

This was a follow-up to the [five function checks](https://github.com/Xinming-Dai/consulting_ledger/tree/5ad8658/audrey/five-claims). A separate R driver ran the authors’ code from scratch using Mia’s known settings, the same one-line repair, and the same Dexter data. Agreement checks whether that experiment can be repeated. It does not establish that two agents independently chose the same procedure.

## What reproduced?

The experiment tested the prediction and sparsity claim [`C-EMPIRICAL-ImprovedPerformance`](https://github.com/Xinming-Dai/consulting_ledger/blob/5ad8658/audrey/transfer-kit/ledger.yaml#L181-L193) on one dataset using hinge loss. Each entry for this run is the mean percentage across seeds, with the sample standard deviation in parentheses. The published values come from [Table 2](https://arxiv.org/pdf/1604.06498v3#page=30) and [Table 3](https://arxiv.org/pdf/1604.06498v3#page=31). Lower values mean fewer classification errors or fewer nonzero weights.

| Method and scoring rule | Error, this run | Error, paper | Nonzero weights, this run | Nonzero weights, paper |
|---|---:|---:|---:|---:|
| Standard stochastic gradient descent (SGD) | 19.92% (1.71) | 7.77% | 48.59% (1.57) | 29.46% |
| Truncated gradient | 18.19% (1.75) | 8.37% | 54.19% (1.19) | 14.74% |
| Stabilized truncated SGD, separate minima | **12.00% (1.09)** | 6.58% | **1.00% (0.09)** | 1.98% |
| Stabilized truncated SGD, final averages | **14.76% (1.15)** | — | **1.00% (0.09)** | — |

The stabilized method’s advantage over these two alternatives carried over. The two alternatives reversed order on both measures relative to the paper. The release contains 7,751 features, while [Table 1](https://arxiv.org/pdf/1604.06498v3#page=27) lists 20,000. The training settings also differ. This limits direct numerical comparisons with the paper.

## Why the scoring rule matters

The [released code](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L268-L275) reports the lowest error seen on the evaluation set across training and all four parallel runs, called chains. That choice favors a low score. Averaging the four errors at the last group of updates, or burst, raised the mean by **2.76 percentage points**. The final average still beat both alternatives on [48 of 50 seeds](analysis/seed_checks.csv).

![For every seed the final average error exceeded the lowest observed error. The means were 14.76% and 12.00%.](scoring.png)

The code also selects the smallest nonzero weight count separately. In **16 of 50 seeds**, no recorded model achieved both minima. For example, [seed 2](analysis/seed_checks.csv) reached 33 errors with 90 nonzero weights. With only 75 nonzero weights, its best result was 34 errors. Reporting 33 errors and 75 weights together would describe a model that was never observed.

## Verify the archived results without retraining

Open a terminal in this folder with R installed. The first command uses only the files in this folder and base R. The second command also checks the corresponding outcome for every seed and method against [Mia’s CSV](https://github.com/Xinming-Dai/consulting_ledger/blob/5ad8658/mia/my-reproduction/dexter-run/results_dexter_hinge_50seeds.csv) when both folders are in the shared repository.

```sh
Rscript --vanilla analyze.R
Rscript --vanilla analyze.R results ../../mia/my-reproduction/dexter-run/results_dexter_hinge_50seeds.csv
```

## Rerun from the shared repository

Training requires macOS, Linux or WSL, R with the `Matrix` package, Git, and either `shasum` or `sha256sum`. The archived run used R 4.4.1 and Matrix 1.7-0. The authors’ source and data are pinned as a Git submodule. From the repository root, run the following commands.

```sh
git submodule update --init --recursive
cd audrey/dexter-run
Rscript --vanilla check_fix.R
Rscript --vanilla run_dexter.R ../../mia/my-reproduction/authors-code rerun 1 50 2
Rscript --vanilla analyze.R rerun results/results.csv rerun-summary
Rscript --vanilla plot.R rerun rerun-summary/scoring.png
```

The last three arguments to the training script specify the first seed, last seed and number of simultaneous seeds. Change the last argument to `1` to use less CPU. Each stabilized fit still uses four chains. Use new directory names for additional reruns. Training and analysis refuse to overwrite existing directories. The analysis requires all 50 seeds. Plotting is optional and requires PNG support in R.

## Rerun from a standalone download

From this folder, fetch the authors’ code and data into a separate directory. The driver checks the four required files before training. No upstream code or dataset is redistributed here.

```sh
git clone https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM.git ../dexter-source
git -C ../dexter-source checkout --detach c80b634f695a6915f06b7ba254e7fcb1a093407d
Rscript --vanilla check_fix.R ../dexter-source
Rscript --vanilla run_dexter.R ../dexter-source rerun 1 50 2
Rscript --vanilla analyze.R rerun results/results.csv rerun-summary
```

## Files and attribution

- [Methods and AI-use disclosure](METHODS.md) covers the ledger claim, split, parameters, sampling, one-line repair and how each metric was calculated.
- [Input checksums](inputs.sha256), [environment](results/environment.txt), [repair check](results/repair_check.txt) and [run log](results/run_log.txt) document the execution.
- [All 150 runs](results/results.csv) and [individual stabilized scores](results/stabilized_checkpoints.csv) support the [summary](analysis/summary.csv), [seed checks](analysis/seed_checks.csv) and [comparison log](analysis/verification.txt).
- [Training](run_dexter.R), [repair test](check_fix.R), [analysis](analyze.R) and [chart](plot.R) are the scripts used for this reproduction.

Ma, Y. and Zheng, T. (2016). [*Stabilized Sparse Online Learning for Sparse Data*](https://arxiv.org/abs/1604.06498v3). [Authors’ R implementation and Dexter data at c80b634](https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/tree/c80b634f695a6915f06b7ba254e7fcb1a093407d). The protocol follows [Mia’s earlier driver](https://github.com/Xinming-Dai/consulting_ledger/blob/5ad8658/mia/my-reproduction/dexter-run/run_dexter.R).

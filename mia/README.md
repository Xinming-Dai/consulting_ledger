# AI for Rigor and Reproducibility: claim-ledger reproduction

This repository documents an AI-assisted reproduction and audit of **Ma and Zheng (2016), “Stabilized Sparse Online Learning for Sparse Data.”** It fulfills Option II, *Build a claim ledger for a new paper*.

**Bottom line:** the claim ledger was a useful map of the method, but it was not reliable enough to use without checking the paper and the released code. The paper's qualitative result reproduced. Its exact numbers did not.

## What worked

- **The ledger as a guide.** Ledger Lab compressed the paper into claims, assumptions, and sources. This led directly to a narrow test of informative truncation and to the Dexter experiment.
- **The qualitative result reproduced.** In a 50-seed Dexter run, stabilized truncated SGD was the sparsest method and had the lowest reported test error.
- **Human checking found the problems.** Comparing the ledger with the paper, the R functions, and the output CSV exposed the errors below.

| Method | Mean test error | Mean nonzero weights | Paper test error | Paper nonzero weights |
|---|---:|---:|---:|---:|
| Standard SGD | 19.92% | 48.59% | 7.77% | 29.46% |
| Truncated gradient | 18.19% | 54.19% | 8.37% | 14.74% |
| Stabilized truncated SGD | 12.00%* | 1.00% | 6.58% | 1.98% |

\*The authors' released code reports the minimum test error over bursts and chains. That selection uses the test set, so it is optimistic. The final-burst alternative is 14.76%.

## What did not work

- **Exact numbers did not reproduce.** The paper reports 6.58% test error and 1.98% nonzero weights for stabilized truncated SGD. This run obtained 12.00% and 1.00%. The bundled Dexter data has 7,751 features, not the 20,000 in the paper's table, and the example settings differ from the paper.
- **Baseline sparsity did not reproduce.** Truncated gradient was less sparse than standard SGD here (54.19% vs 48.59% nonzero weights).
- **The ledger had errors.** The adaptive burst-size formula was wrong but marked `PROVEN`. The gravity-schedule claim was garbled, and the soft-threshold formula was missing.
- **The released code differs from the paper.** The paper specifies per-feature informative truncation. The code uses a uniform or quantile threshold instead. Five of the ten function-level test cases are therefore `not scored`.
- **The code needed a patch and reports an optimistic metric.** One line had to be patched before the hinge experiment would run. The reported stabilized score is selected on the test set.
- **The logistic path was not run.** It has a separate issue.

Details and corrections are in [REFLECTION.md](REFLECTION.md), [Results and evaluation](docs/results-and-evaluation.md), and [ERRATUM.md](ERRATUM.md).

## Start here

- [Short reflection: what worked, what did not, and how to improve the framework](REFLECTION.md)
- [Results and evaluation](docs/results-and-evaluation.md)
- [Erratum and code facts](ERRATUM.md) and [code map](code-map.md)
- [How to rerun the checks](docs/reproduction.md)
- [Project framing, sources, and data](docs/paper-and-data.md)
- [Claim-ledger and AI workflow](docs/workflow.md)
- [Meaningful AI-use disclosure](AI-USE.md)
- [Pre-submission checklist](docs/submission-checklist.md)

The machine-generated ledger is preserved in `ledger.yaml`. It is an artifact under review, not a corrected final specification.

## Repository layout

- `ledger.yaml`, `ledger-v1.yaml`, `method_digest.md`, and related root files: original Ledger Lab outputs.
- `my-reproduction/informative_truncate/`: a narrow Python check of the truncation rule.
- `my-reproduction/dexter-run/`: R driver, one-line patched copy, output CSV, and run log for the Dexter experiment.
- `my-reproduction/authors-code/`: the authors' released code and supplied Dexter data, kept separate from the driver and patch.
- `docs/`: framing, workflow, reproduction, and evaluation documentation.

## Quick rerun

```sh
cd mia/my-reproduction/informative_truncate
python3 run_cases.py

cd ../dexter-run
Rscript run_dexter.R 1 50 results_dexter_hinge_50seeds-rerun.csv
```

The Dexter run requires R and the `Matrix` package and takes about six minutes on the machine used for the recorded run. Full setup, output interpretation, and limitations are in [docs/reproduction.md](docs/reproduction.md).

## Citation and AI transparency

Use the citations in [CITATIONS.bib](CITATIONS.bib). All meaningful AI assistance, retained task descriptions, verification steps, and remaining provenance gaps are documented in [AI-USE.md](AI-USE.md). Before publishing, review the upstream code/data license and complete [the pre-submission checklist](docs/submission-checklist.md).

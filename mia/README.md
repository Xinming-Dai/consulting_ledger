# AI for Rigor and Reproducibility: claim-ledger reproduction

This repository documents an AI-assisted reproduction and audit of **Ma and Zheng (2016), “Stabilized Sparse Online Learning for Sparse Data.”** It fulfills Option II, *Build a claim ledger for a new paper*.

## Executive summary

The claim ledger was useful as a map of the method, but it was not reliable enough to use without checking the paper and the released code. In a 50-seed Dexter experiment, stabilized truncated SGD was the sparsest method and had the lowest reported test error, reproducing the paper's qualitative ordering. The paper's absolute scores did not reproduce. A focused function-level check also exposed a material mismatch: the paper specifies per-feature informative truncation, while the released code uses uniform or quantile-based truncation instead.

| Method | Mean test error | Mean nonzero weights | Paper test error | Paper nonzero weights |
|---|---:|---:|---:|---:|
| Standard SGD | 19.92% | 48.59% | 7.77% | 29.46% |
| Truncated gradient | 18.19% | 54.19% | 8.37% | 14.74% |
| Stabilized truncated SGD | 12.00%* | 1.00% | 6.58% | 1.98% |

\*The authors' released implementation reports the minimum test error over bursts and chains. That selection uses the test set and is optimistic. The final-burst alternative is 14.76%.

## Start here

- [Project framing, sources, and data](docs/paper-and-data.md)
- [Claim-ledger and AI workflow](docs/workflow.md)
- [How to rerun the checks](docs/reproduction.md)
- [Results and evaluation](docs/results-and-evaluation.md)
- [Erratum and code facts](ERRATUM.md) and [code map](code-map.md)
- [Meaningful AI-use disclosure](AI-USE.md)
- [Short reflection](REFLECTION.md)
- [Pre-submission checklist](docs/submission-checklist.md)

The machine-generated ledger is preserved in `ledger.yaml`; it is an artifact under review, not a corrected final specification. `ERRATUM.md` records corrections discovered during the reproduction.

## Repository layout

- `ledger.yaml`, `ledger-v1.yaml`, `method_digest.md`, and related root files: original Ledger Lab outputs.
- `my-reproduction/informative_truncate/`: a deliberately narrow Python check of the truncation rule.
- `my-reproduction/dexter-run/`: separate R driver, one-line patched copy, output CSV, and run log for the Dexter experiment.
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

# Read this first: reproduction kit

This folder is a guided, read-only view of the reproduction. The numbered links point to the original files, which remain where they were.

## Suggested reading order

1. **01-overview.md** — the executive summary: what was tested, what reproduced, and the main limits.
2. **02-ledger-findings.md** — detailed comparison of the supplied ledger, paper, and released code. Read this to understand the most important discrepancy: the paper describes per-feature informative truncation, while the released code does not implement it.
3. **03-dexter-reproduction.md** — results from the 50-seed Dexter experiment, including comparisons with the paper and code issues found.
4. **04-implementation-plan.md** — the specification used for the small `informative_truncate` function before looking at the paper or authors' code.
5. **05-known-gaps.md** — assumptions and underspecified details in that function.

## If you want to inspect the implementation

- `code/informative_truncate.py` — the implementation under test.
- `code/cases.py` — test cases.
- `code/reference.py` — mapping to the authors' operator for comparison.
- `code/run_dexter.R` — independent driver used for the Dexter experiment.
- `code/stsgd_algorithm_hinge.patched.R` — minimally patched copy used by that driver.
- `results/dexter-50-seed-results.csv` — raw results from the Dexter run.

## Original material

`06-authors-original-readme.md` is the original authors' README. Their full unmodified source remains in `../authors-code/`.

## Bottom line

The qualitative claim reproduced: stabilized truncated SGD was both the sparsest method and had the lowest test error in the supplied Dexter run. The paper's absolute scores did not reproduce, partly because the supplied Dexter data and settings differ. The function-level check also found a meaningful paper-versus-released-code mismatch around informative truncation.

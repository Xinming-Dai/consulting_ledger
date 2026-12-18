# Five reproduction attempts

Start with the [combined report](report.md). The [case table](cases.md) lists all 45 frozen comparisons. The [ledger feedback](ledger-feedback.md) explains each difference, the limits of each test and suggested changes to the five claim entries. This package combines the original update-count attempt with the four later attempts on the same final ledger.

## Contents

| Calculation | Preparation | Frozen files | Results |
|---|---|---|---|
| [Updates per group](my-reproduction/adaptive_burst_size/report.md) | [Plan](my-reproduction/adaptive_burst_size/plan.md) · [Gaps](my-reproduction/adaptive_burst_size/gaps.md) | [Function](my-reproduction/adaptive_burst_size/implementation.py) · [Cases](my-reproduction/adaptive_burst_size/cases.py) | [Score](my-reproduction/adaptive_burst_size/score.json) · [Additional tests](my-reproduction/adaptive_burst_size/diagnostics.json) |
| [Shrinking weights](my-reproduction/soft_threshold/report.md) | [Plan](my-reproduction/soft_threshold/plan.md) · [Gaps](my-reproduction/soft_threshold/gaps.md) | [Function](my-reproduction/soft_threshold/implementation.py) · [Cases](my-reproduction/soft_threshold/cases.py) | [Score](my-reproduction/soft_threshold/score.json) · [Values](my-reproduction/soft_threshold/values.json) |
| [Rejection rate](my-reproduction/rejection_rate/report.md) | [Plan](my-reproduction/rejection_rate/plan.md) · [Gaps](my-reproduction/rejection_rate/gaps.md) | [Function](my-reproduction/rejection_rate/implementation.py) · [Cases](my-reproduction/rejection_rate/cases.py) | [Score](my-reproduction/rejection_rate/score.json) · [Values](my-reproduction/rejection_rate/values.json) |
| [Choosing the threshold](my-reproduction/adaptive_gravity/report.md) | [Plan](my-reproduction/adaptive_gravity/plan.md) · [Gaps](my-reproduction/adaptive_gravity/gaps.md) | [Function](my-reproduction/adaptive_gravity/implementation.py) · [Cases](my-reproduction/adaptive_gravity/cases.py) | [Score](my-reproduction/adaptive_gravity/score.json) · [Values](my-reproduction/adaptive_gravity/values.json) |
| [Selection probability](my-reproduction/selection_probability/report.md) | [Plan](my-reproduction/selection_probability/plan.md) · [Gaps](my-reproduction/selection_probability/gaps.md) | [Function](my-reproduction/selection_probability/implementation.py) · [Cases](my-reproduction/selection_probability/cases.py) | [Score](my-reproduction/selection_probability/score.json) · [Values](my-reproduction/selection_probability/values.json) |

Each function folder also contains `frozen.json` with the original time and checksums, `reference.py` for talking to R, `ledger-feedback.md` and `report.md`. When a separate Python calculation was made after freezing, it is in `after-the-freeze.py`. The extra soft-threshold check runs the last statement of the R helper directly.

- [summary.json](summary.json) gives totals, claim IDs, case counts and the original tolerances for each attempt.
- [results.json](results.json) records every input, frozen answer, reference value, outcome, and separate follow-up calculation. Use the function name together with the case ID. Some names occur in more than one function.
- [The three inputs](allowed-inputs/) were the [digest](allowed-inputs/method_digest.md), [code map](allowed-inputs/code-map.md) and [source record](allowed-inputs/source.json). The [full ledger](review/ledger.yaml) was consulted only after freezing the first attempt. The four later writers were isolated from it. The earlier ledger draft and Mia’s independent ledger were outside these comparisons.
- [Author source details](my-reproduction/authors-code/SOURCE.md) identify the two unmodified R files used. They are included for offline use. The rest of the repository, including its dataset, is unnecessary for these tests.

## Rerun all five attempts

Extract the ZIP first. From the directory containing this README, run the command below. It executes the two inspected R source files. The checks were run with Python 3.14.7 and R 4.4.1, with `Rscript` on the command path. No downloads or additional Python packages are required.

```sh
python3 -B -I rerun.py
```

To also repeat the small training example, use the following command. This optional check uses the R package Matrix, version 1.7-0 in the original run.

```sh
python3 -B -I rerun.py --training
```

Both training functions are expected to report an error when they try to read a named field from a numeric vector. The [recorded messages](my-reproduction/adaptive_burst_size/training-check.txt) document this separately. The comparisons use the original relevant functions or statements without changing the training code.

The [runner](rerun.py) verifies the ten frozen files, works on temporary copies and compares the new results with the archived ones. It runs [the kit’s original checker](my-reproduction/blind_check.py), the [burst-size check](my-reproduction/adaptive_burst_size/read_update.R) and the [four subsequent comparisons](my-reproduction/replay_four.py). Both R variants must agree for a numeric reference value. The paper checks and later calculations stay separate. A successful replay means that the original findings, including mismatches, were reproduced.

## How to interpret the outputs

The five writers had no access to the paper or authors’ code during reconstruction. The reviewer had already seen two extra kit summaries while locating the skill, and knew the R code before the last four attempts. The reviewer asked for examples with equal and varying counts and examples with and without earlier observations. The scoring files were frozen before each comparison. The model may have seen the paper in training.

The original checker uses the same generic error prefix for any exception from `reference.py`. Some messages therefore refer to an input the R function cannot accept. The [case table](cases.md) distinguishes these from an undefined numeric output. In [results.json](results.json), a null reference means unscored. A null frozen answer in the threshold calculation means no qualifying value or no data under the recorded assumptions.

Supplementary values appear under `extra`. A usable calculation after supplying missing inputs or consulting the paper cannot raise a frozen score. The first attempt had no scored cases. Do not treat that as a zero-percent match rate.

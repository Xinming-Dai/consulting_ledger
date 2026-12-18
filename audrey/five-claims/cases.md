# All 45 original test cases

[Combined report](report.md) · [Input values and complete precision](results.json) · [Explanation and proposed corrections](ledger-feedback.md)

Each row compares one frozen answer with the shared output from both R files, when available. A dash means the case was unscored. `None` means the frozen function found no solution or had no observations. The displayed numbers use up to eight significant digits. The checker used the unrounded values and the tolerances specified before freezing. Follow-up checks are excluded from the results column.

## 1. Updates between weight reductions

[`C-DESIGN-AdaptiveBurstSize`](my-reproduction/adaptive_burst_size/report.md) · 9 cases · 0 matched · 0 differed · 9 unscored

[Inputs](my-reproduction/adaptive_burst_size/cases.py) · [Comparison code](my-reproduction/adaptive_burst_size/reference.py) · [Original checker output](my-reproduction/adaptive_burst_size/score.json)

| Case | Frozen output | R output in comparable units | Result | Interpretation |
|---|---|---|---|---|
| `one_feature` | 7 | — | Unscored | Missing original feature count. |
| `nine_features` | 23 | — | Unscored | Missing original feature count. |
| `same_product` | 7 | — | Unscored | Missing original feature count. |
| `below_half` | 2 | — | Unscored | Missing original feature count. |
| `above_half` | 3 | — | Unscored | Missing original feature count. |
| `empty_set` | 0 | — | Unscored | Missing original count. The empty-set check later gave infinity in R. |
| `small_positive` | 1 | — | Unscored | Missing original feature count. |
| `tiny_alpha` | 1 | — | Unscored | Missing original feature count. |
| `large_set` | 173 | — | Unscored | Missing original feature count. |

## 2. Shrinking weights at a supplied threshold

[`C-DESIGN-SoftThresholding`](my-reproduction/soft_threshold/report.md) · 8 cases · 6 matched · 0 differed · 2 unscored

[Inputs](my-reproduction/soft_threshold/cases.py) · [Comparison code](my-reproduction/soft_threshold/reference.py) · [Original checker output](my-reproduction/soft_threshold/score.json)

| Case | Frozen output | R output in comparable units | Result | Interpretation |
|---|---|---|---|---|
| `mixed_signs` | [-3.5, 0, 0, 0.5, 2.25] | [-3.5, 0, 0, 0.5, 2.25] | Match | The R rate yielded the supplied amount. |
| `exact_boundaries` | [0, 0] | [0, 0] | Match | The R rate yielded the supplied amount. |
| `zero_amount` | [0, -2, 3.5] | [0, -2, 3.5] | Match | The R rate yielded the supplied amount. |
| `all_below_threshold` | [0, 0, 0] | — | Unscored | No rate gives the supplied amount on these weights. |
| `near_both_boundaries` | [-1e-06, 0, 0, 1e-06] | [-1e-06, 0, 0, 1e-06] | Match | The R rate yielded the supplied amount. |
| `different_amounts_for_equal_weights` | [2, 1.5, 0, 0] | — | Unscored | No rate gives the supplied amount on these weights. |
| `mixed_signs_and_amounts` | [-1.5, 2, 0, 0, 0] | [-1.5, 2, 0, 0, 0] | Match | Used one rate per weight in the R helper. |
| `repeated_common_amount` | [-3.5, 0, 0, 0.5, 2.25] | [-3.5, 0, 0, 0.5, 2.25] | Match | The R rate yielded the supplied amount. |

## 3. Changing the rejection rate

[`C-DESIGN-AnnealingFunction`](my-reproduction/rejection_rate/report.md) · 9 cases · 2 matched · 6 differed · 1 unscored

[Inputs](my-reproduction/rejection_rate/cases.py) · [Comparison code](my-reproduction/rejection_rate/reference.py) · [Original checker output](my-reproduction/rejection_rate/score.json)

| Case | Frozen output | R output in comparable units | Result | Interpretation |
|---|---|---|---|---|
| `excluded_0` | 0.8 | 0.8 | Match | Starting value. |
| `excluded_2` | 0.41970649 | 0.53107077 | Differs | The frozen curve and R calculation differ. |
| `excluded_4` | 0.21515314 | 0.30128481 | Differs | The frozen curve and R calculation differ. |
| `excluded_6` | 0.087385418 | 0.10198366 | Differs | The frozen curve and R calculation differ. |
| `excluded_8` | 0 | -0.073575888 | Differs | The finite R value is outside the probability range. |
| `gamma_negative` | 0.58484686 | 0.46797 | Differs | The frozen curve and R calculation differ. |
| `gamma_zero` | 0.4 | — | Unscored | Both R functions divided zero by zero. |
| `beta0_zero` | 0 | 0 | Match | Zero initial rate. |
| `beta0_one` | 0.47536689 | 0.32192809 | Differs | The frozen curve and R calculation differ. |

## 4. Choosing a threshold for a target rate

[`C-DESIGN-AdaptiveGravityScheme`](my-reproduction/adaptive_gravity/report.md) · 10 cases · 0 matched · 5 differed · 5 unscored

[Inputs](my-reproduction/adaptive_gravity/cases.py) · [Comparison code](my-reproduction/adaptive_gravity/reference.py) · [Original checker output](my-reproduction/adaptive_gravity/score.json)

| Case | Frozen output | R output in comparable units | Result | Interpretation |
|---|---|---|---|---|
| `mixed_signs_and_counts` | 0 | — | Unscored | The counts have no common positive value. |
| `equal_counts` | 0 | 0.45 | Differs | The R amount divided by the common count is positive. |
| `tied_magnitudes` | 0 | 0.875 | Differs | The R amount divided by the common count is positive. |
| `zero_target` | 0 | 3.3333333e-15 | Differs | Exact comparison includes this very small difference. |
| `unit_target_all_zero` | 0 | — | Unscored | The counts have no common positive value. |
| `exactly_at_target` | 0 | 0.075 | Differs | The R amount divided by the common count is positive. |
| `target_too_low` | None | 0.072 | Differs | No qualifying value under the frozen assumptions. |
| `zero_weight_absent` | 0 | — | Unscored | The counts have no common positive value. |
| `nonzero_weight_absent` | None | — | Unscored | The counts have no common positive value. |
| `all_absent` | None | — | Unscored | The counts have no common positive value. |

## 5. Selection with and without earlier observations

[`C-DESIGN-ModifiedSelectionProbability`](my-reproduction/selection_probability/report.md) · 9 cases · 3 matched · 0 differed · 6 unscored

[Inputs](my-reproduction/selection_probability/cases.py) · [Comparison code](my-reproduction/selection_probability/reference.py) · [Original checker output](my-reproduction/selection_probability/score.json)

| Case | Frozen output | R output in comparable units | Result | Interpretation |
|---|---|---|---|---|
| `current_only` | 0.4 | 0.4 | Match | One stage only, with all scheduled steps counted. |
| `earlier_none_selected` | 0.25 | — | Unscored | No R input for earlier opportunities. |
| `earlier_all_selected` | 0.625 | — | Unscored | No R input for earlier opportunities. |
| `both_stages_mixed` | 0.55555556 | — | Unscored | No R input for earlier opportunities. |
| `one_current_observation` | 0.5 | — | Unscored | No R input for earlier opportunities. |
| `earlier_only` | 0.66666667 | — | Unscored | No R input for earlier opportunities. |
| `never_selected` | 0 | 0 | Match | One stage only, with all scheduled steps counted. |
| `always_selected` | 1 | 1 | Match | One stage only, with all scheduled steps counted. |
| `no_observations` | 0 | — | Unscored | No positive denominator. |

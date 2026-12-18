# Estimating a feature's selection probability

The target is the modified selection probability for feature j at stage s, labelled Π̂j,s in [the digest](../../allowed-inputs/method_digest.md) [C-DESIGN-ModifiedSelectionProbability, PROVEN]. The digest refers to equation (16) but omits its contents. The calculation below is an illustration. The status PROVEN applies to the ledger entry only.

## Interface

```python
selection_probability(
    truncation_count: int,
    selected_count: int,
    carried_truncation_count: int = 0,
    carried_selected_count: int = 0,
) -> float
```

Call the function once per feature. The result estimates how often that feature's weight is nonzero immediately after a truncation step that considers the feature. All four counts refer to that same feature.

## Requirements

1. Include both current and carried information [C-DESIGN-ModifiedSelectionProbability, PROVEN]. I take `truncation_count` to count current opportunities to truncate the feature, including times its weight stays nonzero. I take `selected_count` to be the sum of indicators, one for a nonzero weight after an opportunity and zero otherwise.
2. Count previous observations once [C-DESIGN-ModifiedSelectionProbability, PROVEN]. I interpret `carried_truncation_count` and `carried_selected_count` as the corresponding totals from earlier stages that the caller chooses to include. Neither is included in the current counts. Both default to zero.
3. Require nonnegative Python integers, excluding booleans. Each selected count must be at most its corresponding truncation count. Raise `TypeError` for invalid types and `ValueError` for invalid counts. These checks follow from the interpretation in steps 1 and 2.
4. Estimate a probability from the counts [C-DESIGN-ModifiedSelectionProbability, PROVEN]. For this illustration I give every opportunity equal weight and compute

   ```python
   (selected_count + carried_selected_count) / (truncation_count + carried_truncation_count)
   ```

   If neither stage history nor current observations contain an opportunity, return `0.0` by convention. Otherwise the result is a fraction in [0, 1].
5. Return only the estimate. The digest mentions multiple parallel runs [C-DESIGN-ParallelVarianceReduction, PROVEN] but gives no rule for combining them. If several runs contribute, the caller supplies counts already summed across them. The function neither updates stored counts nor makes a keep-or-remove decision.

## Checks

Use small integer inputs with hand-computable fractions. Hold the current counts fixed while varying the earlier counts, compare unequal stage sizes, and check the limits of no selections, all selections, no current evidence and no evidence at all. Use deterministic cases with absolute and relative tolerances of `1e-12`.

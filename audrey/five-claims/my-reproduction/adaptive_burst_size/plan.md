# Planning the next burst

`adaptive_burst_size(K0, alpha, previous_size) -> int`

The result counts the updates in **one burst** in the next stage. A burst is a group of consecutive updates. The digest does not say how many bursts a stage contains. See `method_digest.md`, C-DESIGN-AdaptiveBurstSize (PROVEN) and A-DESIGN-EqualInfo (implicit).

1. Take `K0` as the starting burst size and `previous_size` as the number of features in the stable set at the previous stage. Accept a positive integer for `K0` and a nonnegative integer for `previous_size`. These count restrictions are interpretations of C-DESIGN-AdaptiveBurstSize (PROVEN).
2. Accept a finite positive number for `alpha`. Positivity comes from A-DESIGN-AlphaPositive (explicit). The input types and error handling are local choices listed in [gaps.md](gaps.md).
3. Compute the size for this stage as `K0 * log(1 + alpha * previous_size)` from C-DESIGN-AdaptiveBurstSize (PROVEN). Use the natural logarithm, evaluated with Python's `math.log1p`.
4. Return zero when the previous set is empty. Otherwise round to the nearest integer, taking the even integer at a tie, and return at least one update. The formula in C-DESIGN-AdaptiveBurstSize (PROVEN) gives zero for the empty set. Converting positive values to whole updates is a local choice.

The status labels above are copied from the digest. They do not establish the additional choices in [gaps.md](gaps.md).

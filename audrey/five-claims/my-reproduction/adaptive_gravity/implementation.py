"""One-stage calculation following plan.md. See gaps.md for the assumed fraction."""

from math import isfinite


def adaptive_gravity(weights, counts, beta_s):
    """Return the smallest qualifying base gravity, or None if undefined or impossible."""
    if type(beta_s) not in (int, float) or not 0 <= beta_s <= 1:
        raise ValueError("beta_s must be a number in [0, 1]")
    if not isinstance(weights, (list, tuple)) or not isinstance(counts, (list, tuple)):
        raise ValueError("weights and counts must be lists or tuples")
    if len(weights) != len(counts):
        raise ValueError("weights and counts must have the same length")

    eligible = 0
    truncated_at_zero = 0
    for weight, count in zip(weights, counts):
        if type(weight) is not int and (type(weight) is not float or not isfinite(weight)):
            raise ValueError("weights must be finite numbers")
        if type(count) is not int or count < 0:
            raise ValueError("counts must be nonnegative integers")
        if count == 0:
            continue
        eligible += 1
        # At g0 = 0, |weight| <= g0 * count holds exactly for a zero weight.
        if weight == 0:
            truncated_at_zero += 1

    if eligible == 0:
        return None
    if truncated_at_zero / eligible <= beta_s:
        return 0.0
    # Increasing g0 cannot lower the fraction under the assumed test.
    return None

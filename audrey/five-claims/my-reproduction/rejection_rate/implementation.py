from math import exp, isfinite


def rejection_rate(sparsity: float, beta0: float, gamma: float) -> float:
    """Evaluate the illustrative curve in plan.md for one stage."""
    if not 0.0 <= sparsity <= 1.0:
        raise ValueError("sparsity must be in [0, 1]")
    if not 0.0 <= beta0 <= 1.0:
        raise ValueError("beta0 must be in [0, 1]")
    if not isfinite(gamma):
        raise ValueError("gamma must be finite")

    if sparsity == 0.0:
        return float(beta0)
    if sparsity == 1.0:
        return 0.0

    if gamma > 0.0:
        # Scale both parts of the fraction by exp(-gamma) to avoid overflow.
        numerator = (1.0 - sparsity) * exp(-gamma)
        denominator = numerator + sparsity
    else:
        numerator = 1.0 - sparsity
        denominator = numerator + exp(gamma) * sparsity
    return beta0 * (numerator / denominator)

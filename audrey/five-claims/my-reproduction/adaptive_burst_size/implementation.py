import math


def adaptive_burst_size(K0: int, alpha: float, previous_size: int) -> int:
    """Return updates per burst for the next stage (C-DESIGN-AdaptiveBurstSize)."""
    if type(K0) is not int or type(previous_size) is not int:
        raise TypeError("K0 and previous_size must be integers")
    if type(alpha) not in (int, float):
        raise TypeError("alpha must be an integer or float")
    if K0 <= 0:
        raise ValueError("K0 must be positive")
    if previous_size < 0:
        raise ValueError("previous_size must be nonnegative")
    if alpha <= 0 or (type(alpha) is float and not math.isfinite(alpha)):
        raise ValueError("alpha must be finite and positive")
    if previous_size == 0:
        return 0

    size = K0 * math.log1p(alpha * previous_size)
    return max(1, round(size))

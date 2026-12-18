"""Distinguish the printed rule and the R code. No changes to frozen files.

The probability following Eq. (11) counts ratios above the proposed value.
https://arxiv.org/pdf/1604.06498#page=16
The R helper takes the default sample quantile of current weight magnitudes.
https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634/lib/stsgd_algorithm_hinge.R#L7-L17
https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html
"""
import math


def current_threshold(weights, beta_s):
    """Python translation of the common R amount, before any unit conversion."""
    x = sorted(abs(w) for w in weights)
    pos = (len(x) - 1) * beta_s
    left = math.floor(pos)
    right = math.ceil(pos)
    return x[left] + (pos-left) * (x[right] - x[left])


def printed_fraction(changes, counts, threshold):
    """One finite collection of change/count pairs in the printed fraction."""
    ratios = [abs(change/count) for change,count in zip(changes, counts) if count > 0]
    if not ratios:
        return None
    return sum(value > threshold for value in ratios) / len(ratios)


def example():
    # One example with changes supplied separately from the frozen raw weights.
    changes, counts = [2.0, -4.0], [2, 2]
    values = [printed_fraction(changes, counts, x) for x in (0, 1, 2, 100)]
    assert values == [1.0, 0.5, 0.0, 0.0]
    return dict(changes=changes, counts=counts, thresholds=[0,1,2,100], fractions=values)


if __name__ == "__main__":
    print(example())

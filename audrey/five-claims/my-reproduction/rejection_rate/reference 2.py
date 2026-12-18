"""Convert the frozen inputs for the original statements in both R files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from r_bridge import NotComparable, both


def rejection_rate(sparsity, beta0, gamma):
    # The frozen plan uses eight original features. R takes the retained count.
    p = 8
    retained = p * (1 - sparsity)
    if int(retained) != retained:
        raise NotComparable("Input is not a fraction out of eight.")
    return both("schedule", int(retained), p, beta0, gamma)

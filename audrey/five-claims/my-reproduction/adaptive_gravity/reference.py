"""Convert the frozen inputs for the original statements in both R files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from r_bridge import NotComparable, both


def adaptive_gravity(weights, counts, beta_s):
    # The R step yields one common amount. In the frozen plan the amount
    # equals base gravity times count. Convert units only for a common count.
    if not counts or len(set(counts)) != 1 or counts[0] <= 0:
        raise NotComparable("No common positive count converts the R amount into the frozen base threshold.")
    return both("threshold", weights, beta_s) / counts[0]

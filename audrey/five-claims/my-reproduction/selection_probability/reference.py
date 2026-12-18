"""Convert the frozen inputs for the original statements in both R files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from r_bridge import NotComparable, both


def selection_probability(truncation_count, selected_count, carried_truncation_count=0, carried_selected_count=0):
    if carried_truncation_count or carried_selected_count:
        raise NotComparable("No corresponding R input for a separate count of previous opportunities.")
    if truncation_count == 0:
        raise NotComparable("No positive denominator for the R rejection fraction.")
    # Compare the single-stage special case where all scheduled steps count.
    # Rejections are the complement of selections. The original assignment
    # returns the rejected fraction, so convert its output back to retention.
    rejected = truncation_count - selected_count
    return 1.0 - both("rejection_fraction", rejected, truncation_count)

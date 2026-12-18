"""Convert the frozen inputs for the original statements in both R files."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from r_bridge import NotComparable, both


def soft_threshold(w, g):
    magnitudes = list(map(abs, w))
    amounts = g if isinstance(g, list) else [g]
    if min(amounts) < min(magnitudes) or max(amounts) > max(magnitudes):
        raise NotComparable("At least one amount lies outside the range of absolute weights. No R rate supplies it.")
    return both("soft", w, g)

"""Separate checks using the missing original feature count, after the freeze.

Sources: Ma & Zheng, §5, pp. 24–25 (https://arxiv.org/pdf/1604.06498#page=24)
and stsgd_algorithm_hinge.R:234 and stsgd_algorithm_logistic.R:229 at c80b634.
Run with python3 -B after-the-freeze.py. No file in the freeze is changed.
"""
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
from cases import CASES
from implementation import adaptive_burst_size
from reference import read_both

HERE = Path(__file__).resolve().parent


def corrected_burst_size(K0, p, previous_size):
    """Only the update after removal, when one or more features remain.

    The paper's alpha is fixed to the R files' Theta, 0.5. No stage history
    is available to decide when to update, so the caller supplies that context.
    """
    if not (0 < previous_size < p and K0 > 0):
        raise ValueError("Use a positive K0 and 0 < previous_size < p")
    return math.ceil(K0 * math.log(1 / (0.5 * (previous_size / p))))


@lru_cache(maxsize=None)
def observe(K0, alpha, previous_size, p):
    actual = read_both(K0, alpha, previous_size, p=p)
    if previous_size == 0:
        assert all(v == math.inf for v in actual.values())
        return {"p": p, "hinge": "Inf", "logistic": "Inf", "corrected": None}
    result = corrected_burst_size(K0, p, previous_size)
    assert result == actual["hinge"] == actual["logistic"], (p, actual, result)
    return {"p": p, **{key: int(val) for key, val in actual.items()}, "corrected": result}


def run():
    for filename, digest in json.loads((HERE / "frozen.json").read_text())["sha256"].items():
        if hashlib.sha256((HERE / filename).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Frozen file has changed: {filename}")
    # Two examples of possible numerical coincidences, chosen after seeing the formulas.
    example_p = {"nine_features": 42, "large_set": 50_000_000}
    rows = []
    for case in CASES:
        inputs = case["inputs"]
        m = inputs["previous_size"]
        frozen = adaptive_burst_size(**inputs)
        row = {**case, "frozen_output": frozen}
        if m == 0:
            row["empty_set"] = observe(**inputs, p=4)
        else:
            # A removal implies p >= m+1. The R expression increases or remains
            # unchanged as p increases. Thus p=m+1 provides the minimum.
            low = row["minimum"] = observe(**inputs, p=m+1)
            row["frozen_below_minimum"] = frozen < low["hinge"]
            row["half_retained"] = observe(**inputs, p=2*m)
            row["tenth_retained"] = observe(**inputs, p=10*m)
            if case["id"] in example_p:
                equal = row["possible_match"] = observe(**inputs, p=example_p[case["id"]])
                assert equal["hinge"] == frozen
        rows.append(row)
    result = {
        "scope": "R assignments only. Added p after the freeze. Not the blind score.",
        "R_Theta": 0.5,
        "below_minimum": sum(r.get("frozen_below_minimum", False) for r in rows),
        "cases": rows,
    }
    (HERE / "diagnostics.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for row in rows:
        print(row["id"], row["frozen_output"], *(row.get(key, {}).get("hinge","-")
              for key in ("minimum","half_retained","tenth_retained","possible_match","empty_set")))
    print("Frozen outputs below the smallest possible R update:", result["below_minimum"])


if __name__ == "__main__":
    run()

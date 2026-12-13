"""Run the frozen informative-truncation cases against the Python function and reference.

The reference intentionally raises NotImplementedError for per-feature gravity because
the released code at commit c80b634 has no corresponding operator. Those cases are
reported as "not scored", not as passes.
"""

import numpy as np

from cases import ATOL, CASES, RTOL
from implementation import informative_truncate as candidate
from reference import informative_truncate as reference


def main():
    matched = not_scored = failed = 0
    for case in CASES:
        values = case["inputs"]
        actual = candidate(
            values["w"], values["counters"], values["g0"], values["eta"]
        )
        try:
            expected = reference(
                values["w"], values["counters"], values["g0"], values["eta"]
            )
        except NotImplementedError as exc:
            not_scored += 1
            print(f"NOT SCORED  {case['id']}: {exc}")
            continue

        if np.allclose(actual, expected, rtol=RTOL, atol=ATOL):
            matched += 1
            print(f"MATCH       {case['id']}")
        else:
            failed += 1
            print(f"FAIL        {case['id']}: expected {expected}, got {actual.tolist()}")

    print(f"\nSummary: {matched} matches, {not_scored} not scored, {failed} failures")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

"""Compare two sources after freezing implementation.py and cases.py.

Ma and Zheng, Stabilized Sparse Online Learning for Sparse Data, §3.3,
Equation (12) and the definition of d_s immediately below it
https://arxiv.org/html/1604.06498v3#S3.SS3

The authors' anneal_beta function appears in both R files
https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_hinge.R#L42-L50
https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM/blob/c80b634f695a6915f06b7ba254e7fcb1a093407d/lib/stsgd_algorithm_logistic.R#L41-L49

The frozen cases give the fraction excluded. The paper's d_s and the R
function's dd both give the fraction retained. Both calculations below
use Python. Run this file directly to see the nine cases side by side.
"""

from math import exp, isclose, isnan, log, log1p
from pathlib import Path
from runpy import run_path
from typing import Optional


def printed_rate(sparsity: float, beta0: float, gamma: float) -> float:
    """Evaluate Equation (12) using the paper's definition of d_s."""
    retained = 1.0 - sparsity
    if gamma >= 0.0:
        return beta0 * (exp(-gamma * retained) - retained * exp(-gamma))
    # log1p(x) evaluates log(1 + x) accurately even for small x.
    return beta0 * log1p(-gamma * (1.0 - retained)) / log1p(-gamma)


def code_rate(sparsity: float, beta0: float, gamma: float) -> Optional[float]:
    """Translate anneal_beta to Python. Represent R's NaN by None."""
    retained = 1.0 - sparsity
    if gamma > 0.0:
        # Only the first term carries beta0 in both R files.
        rate = beta0 * exp(gamma * (retained - 1.0)) - (1.0 - retained) * exp(-gamma)
    else:
        denominator = log(1.0 - gamma)
        if denominator == 0.0:
            # At gamma = 0 both logarithms are zero. R returns NaN for 0/0.
            return None
        rate = beta0 * log(-gamma * retained + 1.0) / denominator
    return None if isnan(rate) else rate


def main() -> None:
    frozen = run_path(str(Path(__file__).with_name("cases.py")))

    def check(actual, expected):
        if actual is None or not isclose(
            actual, expected, rel_tol=frozen["RTOL"], abs_tol=frozen["ATOL"]
        ):
            raise AssertionError(f"Expected {expected}, got {actual}")

    # Check the two endpoints independently for each sign of gamma.
    for gamma in (-1.0, 0.0, 1.0):
        check(printed_rate(0.0, 0.8, gamma), 0.0)
        check(printed_rate(1.0, 0.8, gamma), 0.8)
    for gamma in (-1.0, 1.0):
        check(code_rate(0.0, 0.8, gamma), 0.8)
    check(code_rate(1.0, 0.8, -1.0), 0.0)
    check(code_rate(1.0, 0.8, 1.0), -0.2 * exp(-1.0))
    for sparsity in (0.0, 0.5, 1.0):
        if code_rate(sparsity, 0.8, 0.0) is not None:
            raise AssertionError("Expected NaN from the R formula at gamma = 0")

    print("Endpoint and zero-gamma checks passed. Both columns use Python.")
    print(f"{'Case':<16} {'Excluded':>8} {'beta0':>6} {'gamma':>6} "
          f"{'Equation (12)':>16} {'R formula':>16}")
    for case in frozen["CASES"]:
        inputs = case["inputs"]
        paper = printed_rate(**inputs)
        code = code_rate(**inputs)
        shown = "NaN (0/0)" if code is None else f"{code:.12f}"
        print(f"{case['id']:<16} {inputs['sparsity']:>8.2f} "
              f"{inputs['beta0']:>6.1f} {inputs['gamma']:>6.1f} "
              f"{paper:>16.12f} {shown:>16}")


if __name__ == "__main__":
    main()

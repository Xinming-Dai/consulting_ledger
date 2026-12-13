"""Reference: calls the authors' R function; only converts inputs and outputs.

Authors' repo at commit c80b634 has NO function with per-feature, counter-proportional gravity.
The closest is soft_truncate_operator2(v, a) in lib/truncated_grad_logistic.R: ONE gravity `a` for every feature.
That equals informative_truncate exactly when a single gravity describes the case:
  - all counters equal  -> a = eta * g0 * counter
  - eta * g0 == 0       -> a = 0
For any other case the authors' code cannot express it, so this raises NotImplementedError (case is "not scored").
"""
import subprocess
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "authors-code" / "lib" / "truncated_grad_logistic.R"

R_CODE = r"""
args <- commandArgs(trailingOnly = TRUE)
suppressMessages(source(args[1]))
v <- as.numeric(strsplit(args[2], ",")[[1]])
a <- as.numeric(args[3])
out <- as.numeric(soft_truncate_operator2(v, a)$v_new)
cat(format(out, digits = 17), sep = ",")
"""


def informative_truncate(w, counters, g0, eta):
    if len(w) != len(counters):
        raise ValueError("w and counters must have the same length")
    if eta * g0 == 0:
        a = 0.0
    elif len(set(counters)) == 1:
        a = eta * g0 * counters[0]
    else:
        raise NotImplementedError(
            "authors' code has only uniform gravity (soft_truncate_operator2); "
            "no per-feature counter-proportional gravity exists in this commit")
    res = subprocess.run(
        ["Rscript", "--vanilla", "-e", R_CODE, str(LIB), ",".join(repr(float(x)) for x in w), repr(float(a))],
        capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip()[-300:])
    return [float(x) for x in res.stdout.strip().split(",")]

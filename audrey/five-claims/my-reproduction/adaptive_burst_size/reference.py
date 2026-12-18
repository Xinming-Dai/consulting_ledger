"""Run the authors' original R assignments without supplying an invented feature count."""
import hashlib
import math
import os
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent
SOURCE_HASHES = {
    "hinge": "b10b92becf6063129cbbb2fa165ace408b909ce02f2b586f88fe5e63440556e5",
    "logistic": "d692be9327b27e17a342205b6879db031c80ec3c9b7dc0928ea9a123babc55d2",
}


def _repository():
    if "STSGD_REPO" in os.environ:
        return Path(os.environ["STSGD_REPO"]).resolve()
    local = HERE.parent / "authors-code"
    if local.is_dir():
        return local
    # When reading this report in the original workspace, the checkout is in work/.
    return HERE.parents[2] / "work" / "my-reproduction" / "authors-code"


def _run(*args):
    repo = _repository()
    for name, expected in SOURCE_HASHES.items():
        file = repo / "lib" / f"stsgd_algorithm_{name}.R"
        if hashlib.sha256(file.read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"{file.name} differs from inspected commit c80b634")
    proc = subprocess.run(
        ["Rscript", "--vanilla", str(HERE / "read_update.R"), str(repo), *map(str, args)],
        capture_output=True, text=True, timeout=30, cwd=HERE, check=True,
    )
    return proc.stdout.strip().splitlines()


def read_both(K0, alpha, previous_size, *, p=None):
    """Return the two R outcomes. No p is supplied by the frozen inputs."""
    args = [K0, alpha, previous_size]
    if p is not None:
        args.append(p)
    lines = _run("update", *args)
    values = dict(line.split("\t", 1) for line in lines)
    if set(values) != set(SOURCE_HASHES):
        raise RuntimeError(f"Unexpected R output {lines!r}")
    if any(v.startswith("ERROR") for v in values.values()):
        detail = ", ".join(f"{key} {val}" for key, val in values.items())
        if p is None and all("'p'" in v for v in values.values()):
            raise ValueError("Frozen inputs omit the original feature count p. " + detail)
        raise RuntimeError(detail)
    return {key: float(val) for key, val in values.items()}


def adaptive_burst_size(K0, alpha, previous_size):
    # The update is inline. read_update.R executes the original assignment
    # from the body of each trainer, without translating the calculation.
    answers = read_both(K0, alpha, previous_size)
    if len(set(answers.values())) != 1:
        raise ValueError(f"R variants disagree {answers!r}")
    count = answers["hinge"]
    if not math.isfinite(count) or not count.is_integer():
        raise ValueError("The authors' calculation did not return a finite count")
    return int(count)


if __name__ == "__main__":
    # Optional check of the actual training functions. Separate from scoring.
    print("\n".join(_run("train")))

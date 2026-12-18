"""Run both inspected R files at c80b634. No external Python dependencies."""
from functools import lru_cache
from pathlib import Path
import hashlib
import math
import os
import subprocess

HERE = Path(__file__).resolve().parent
HASHES = {
    "hinge": "b10b92becf6063129cbbb2fa165ace408b909ce02f2b586f88fe5e63440556e5",
    "logistic": "d692be9327b27e17a342205b6879db031c80ec3c9b7dc0928ea9a123babc55d2",
}


class NotComparable(ValueError):
    """The two interfaces cannot be aligned on this input."""


def repository():
    if "STSGD_REPO" in os.environ:
        return Path(os.environ["STSGD_REPO"]).resolve()
    paths = [HERE / "authors-code", HERE.parent / "authors-code"]
    paths.extend(p / "work" / "my-reproduction" / "authors-code" for p in list(HERE.parents)[:3])
    for path in paths:
        if path.is_dir():
            return path
    raise FileNotFoundError("Set STSGD_REPO to the local repository. See README.md.")


def check_source():
    repo = repository()
    for loss, digest in HASHES.items():
        path = repo / "lib" / f"stsgd_algorithm_{loss}.R"
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise RuntimeError(f"{path.name} differs from the inspected c80b634 source")
    return repo


def _encode(x):
    if isinstance(x, (tuple, list)):
        return ",".join(str(y) for y in x)
    return str(x)


@lru_cache(maxsize=None)
def _call(task, *args):
    command = ["Rscript", "--vanilla", str(HERE / "compare.R"), str(check_source()), task, *args]
    proc = subprocess.run(command, text=True, capture_output=True, timeout=30, cwd=HERE)
    if proc.returncode:
        raise RuntimeError(proc.stderr.strip())
    rows = {}
    for line in proc.stdout.splitlines():
        key, values = line.split("\t")
        rows[key] = tuple(float(x) for x in values.split(","))
    if rows.keys() != HASHES.keys():
        raise RuntimeError("Missing output from an R variant")
    a,b = rows["hinge"],rows["logistic"]
    if len(a)!=len(b) or not all(x==y or (math.isnan(x) and math.isnan(y)) for x,y in zip(a,b)):
        raise RuntimeError(f"R variants disagree: {rows}")
    return a


def both(task, *args):
    """Only return a number if the two R sources agreed."""
    values = _call(task, *map(_encode,args))
    if not all(math.isfinite(v) for v in values):
        raise NotComparable(f"Both R variants returned {values[0]} for {task}.")
    if task in ("soft","isolated"):
        return list(values)
    if len(values)!=1:
        raise RuntimeError("Expected a single R value")
    return values[0]

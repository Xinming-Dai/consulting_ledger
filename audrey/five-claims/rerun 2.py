"""Replay the five comparisons without changing archived results. See README.md."""
from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "my-reproduction"
ATTEMPTS = {
    "adaptive_burst_size": "C-DESIGN-AdaptiveBurstSize",
    "soft_threshold": "C-DESIGN-SoftThresholding",
    "rejection_rate": "C-DESIGN-AnnealingFunction",
    "adaptive_gravity": "C-DESIGN-AdaptiveGravityScheme",
    "selection_probability": "C-DESIGN-ModifiedSelectionProbability",
}
BURST = "adaptive_burst_size"


def read(file):
    return json.loads(file.read_text(encoding="utf-8"))


def check_frozen(base):
    for name in ATTEMPTS:
        folder = base / name
        checks = read(folder / "frozen.json")["sha256"]
        if set(checks) != {"implementation.py", "cases.py"}:
            raise ValueError(f"Missing checksums for {name}")
        for file, expected in checks.items():
            if hashlib.sha256((folder / file).read_bytes()).hexdigest() != expected:
                raise ValueError(f"Changed frozen file {name}/{file}")


def collect(base):
    """Build one row per frozen case and count each pair of R variants once."""
    totals = Counter()
    groups, records = [], []
    for name, ledger_id in ATTEMPTS.items():
        folder = base / name
        score = read(folder / "score.json")
        assert score["function"] == name
        assert read(folder / "frozen.json")["frozen_at"] == score["frozen_at"]
        details = read(folder / ("diagnostics.json" if name == BURST else "values.json"))
        outcomes = Counter(c["result"] for c in score["cases"])
        counts = {
            "cases": len(score["cases"]), "scored": score["scored"],
            "matched": outcomes["match"], "differed": outcomes["differs"],
            "unscored": outcomes["not scored"]
        }
        assert counts["matched"] == score["matched"]
        assert counts["scored"] == counts["matched"] + counts["differed"]
        assert counts["unscored"] == score["not_scored"] == counts["cases"]-counts["scored"]
        assert counts["cases"] == len(details["cases"]) == len(set(c["id"] for c in score["cases"]))
        totals.update(counts)
        groups.append({"function":name, "ledger_id":ledger_id, **counts,
                       "frozen_at":score["frozen_at"], "rtol":score["rtol"], "atol":score["atol"]})
        for case, info in zip(score["cases"], details["cases"]):
            assert case["id"] == info["id"]
            if name == BURST:
                assert case["result"] == "not scored" and "feature count p" in case["why"]
                entry = {"id":case["id"], "inputs":info["inputs"], "frozen":info["frozen_output"],
                         "reference":None, "result":case["result"],
                         "reason":"The original feature count p is absent from the frozen inputs.",
                         "extra":{k:v for k,v in info.items() if k not in ("id","inputs","frozen_output")}}
            else:
                assert case["result"] == info["result"]
                entry = info
            records.append({"function":name, "ledger_id":ledger_id, **entry})
    summary = {"paper":"https://arxiv.org/abs/1604.06498v3",
               "repository":"https://github.com/TZstats-Columbia/StablizedTruncatedSGD-YTM",
               "commit":"c80b634f695a6915f06b7ba254e7fcb1a093407d",
               "totals":dict(totals), "attempts":groups}
    values = {"scope":"Original comparison outcomes. Extra fields describe separate tests after freezing.",
              "cases":records}
    return summary, values


def compare_values(saved, new, location):
    """Check the replay against the archive. Scoring uses the original tolerances."""
    if isinstance(saved, dict) and isinstance(new, dict) and saved.keys()==new.keys():
        for key in saved:
            compare_values(saved[key], new[key], f"{location}.{key}")
    elif isinstance(saved, list) and isinstance(new, list) and len(saved)==len(new):
        for i,(a,b) in enumerate(zip(saved,new)):
            compare_values(a,b,f"{location}[{i}]")
    elif isinstance(saved, float) and isinstance(new, float):
        if not math.isclose(saved, new, rel_tol=1e-12, abs_tol=0):
            raise ValueError(f"Numerical replay changed at {location}: {saved} vs {new}")
    elif saved != new:
        raise ValueError(f"Archive and replay differ at {location}")


def replay(training):
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    if not shutil.which("Rscript"):
        raise SystemExit("Rscript is required to rerun the comparisons.")
    check_frozen(ARCHIVE)
    stored_summary,stored_values=collect(ARCHIVE)
    assert stored_summary==read(ROOT/"summary.json")
    assert stored_values==read(ROOT/"results.json")
    with TemporaryDirectory(prefix="five-claims-") as tmp:
        scratch = Path(tmp) / "my-reproduction"
        shutil.copytree(ARCHIVE,scratch,ignore=shutil.ignore_patterns(
            "score.json","diagnostics.json","summary.json","values.json","training-check.txt","__pycache__"))
        env = {**os.environ, "STSGD_REPO":str(scratch/"authors-code"), "LANGUAGE":"en", "LC_ALL":"C"}
        def run(*args, isolated=True):
            cmd = [sys.executable, "-B"] + (["-I"] if isolated else []) + list(args)
            proc=subprocess.run(cmd, cwd=scratch, env=env, capture_output=True, text=True, timeout=240)
            if proc.returncode:
                raise RuntimeError(proc.stdout + proc.stderr)
            return proc.stdout

        print("Checking burst size and the separate examples with a supplied feature count...", flush=True)
        run("blind_check.py","compare",BURST)
        run(BURST+"/after-the-freeze.py", isolated=False)
        if training:
            result=run(BURST+"/reference.py")
            if result.strip() != (ARCHIVE/BURST/"training-check.txt").read_text().strip():
                raise RuntimeError("The separate training check changed. Is the R package Matrix installed?\n"+result)
            print("Both training functions repeated the recorded error at trunc$v_new.",flush=True)
        print("Running both R sources for the other four functions...",flush=True)
        run("replay_four.py")
        check_frozen(scratch)
        summary,values=collect(scratch)
        compare_values(stored_summary,summary,"summary")
        compare_values(stored_values,values,"results")
        for a in summary["attempts"]:
            print(f"{a['function']:<24} {a['matched']} matched, {a['differed']} differed, {a['unscored']} unscored")
        print("All five comparisons and supplementary calculations agree with the archive.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--training",action="store_true",help="Also repeat the separate failing training example (uses Matrix).")
    replay(parser.parse_args().training)

"""Run the unchanged kit checker and write per-case values and supplemental checks."""
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from r_bridge import NotComparable, both, check_source
import blind_check

NAMES = ("soft_threshold", "rejection_rate", "adaptive_gravity", "selection_probability")


def check_one(name):
    directory = ROOT/name
    frozen = json.loads((directory/"frozen.json").read_text())
    for file, digest in frozen["sha256"].items():
        if hashlib.sha256((directory/file).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Frozen file changed: {name}/{file}")
    subprocess.run([sys.executable, "-B", "-I", str(ROOT/"blind_check.py"), "compare", str(directory)],
                   check=True, cwd=ROOT)
    score = json.loads((directory/"score.json").read_text())
    cases = runpy.run_path(str(directory/"cases.py"))
    mine = runpy.run_path(str(directory/"implementation.py"))[name]
    reference = runpy.run_path(str(directory/"reference.py"))[name]
    extra = directory/"after-the-freeze.py"
    amended = runpy.run_path(str(extra)) if extra.is_file() else {}
    rows = []
    assert len(cases["CASES"]) == len(score["cases"])
    for case, checked in zip(cases["CASES"], score["cases"]):
        assert case["id"] == checked["id"]
        x = case["inputs"]
        result = mine(**x)
        row = {**case, "frozen": result}
        try:
            value = reference(**x)
        except NotComparable as reason:
            row.update(reference=None, reason=str(reason), result="not scored")
        else:
            diff = blind_check.diff(value, result, cases["RTOL"], cases["ATOL"])
            row.update(reference=value, result="differs" if diff else "match")
        if checked["result"] != row["result"]:
            raise ValueError(f"Independent replay differs from checker: {row}")
        if name == "soft_threshold":
            raw = both("isolated", x["w"], x["g"])
            assert blind_check.diff(raw, result, cases["RTOL"], cases["ATOL"]) is None
            row["extra"] = {"original_final_step_with_supplied_amounts":raw}
        elif name == "rejection_rate":
            paper = amended["printed_rate"](**x)
            translated = amended["code_rate"](**x)
            assert blind_check.diff(translated, row["reference"], 1e-12, 1e-12) is None
            row["extra"] = {"printed_equation_12":paper,"python_translation_of_R":translated}
        elif name == "adaptive_gravity":
            raw = both("threshold", x["weights"], x["beta_s"])
            translated = amended["current_threshold"](x["weights"],x["beta_s"])
            assert blind_check.diff(raw, translated, 1e-14, 0) is None
            row["extra"] = {"R_amount_before_conversion":raw,"python_translation_of_R":translated}
        elif name == "selection_probability":
            row["extra"] = {f"equation_16_delta_{cutoff}":amended["printed_selection"](**x, delta=cutoff)
                            for cutoff in (0,4)}
        rows.append(row)
    out = {"function":name, "note":"Extra values are post-freeze checks outside the score.",
           "reference":"Hinge and logistic R sources must agree for each reported reference value.",
           "cases":rows}
    if name == "adaptive_gravity":
        out["separate_equation_11_example"] = amended["example"]()
    (directory/"values.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    return {key:score[key] for key in ("function","matched","scored","not_scored","rtol","atol")}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O, so all checks run.")
    check_source()
    summary = [check_one(name) for name in NAMES]
    (ROOT/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("All checks agree with the saved scores.")

#!/usr/bin/env python3
"""Mutant check: each mutant is one edit to one source file, applied to a throwaway copy of the repo.
The test suite runs in the copy and must fail. Files in this repo are never changed.
Exit 0 only when the unedited copy passes and every mutant is killed. A mutant whose old text is not
found exactly once counts as not killed."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKIP = shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", ".tmp", "*.pyc")

# (file, old text, new text, label)
MUTANTS = [
    ("policy/formulas.py", "math.sqrt(2 * annual_demand * order_cost / holding_cost)",
     "math.sqrt(annual_demand * order_cost / holding_cost)", "EOQ without the factor 2"),
    ("policy/formulas.py", "z * math.sqrt(lead_time * sigma_d**2",
     "z * math.sqrt(lead_time**2 * sigma_d**2", "safety stock scales demand variance by L squared"),
    ("policy/simulate.py", "while on_hand + on_order <= reorder_point:",
     "while on_hand + on_order < reorder_point:", "reorder trigger needs strictly below the point"),
    ("policy/simulate.py", "mean_demand * 52 / avg_inv", "mean_demand * 12 / avg_inv",
     "turns annualised with 12 weeks"),
    ("lab/forecast.py", "window = history[-k:]", "window = history[:k]",
     "moving average over the oldest window"),
    ("lab/forecast.py", "level = history[0]", "level = 0.0", "exponential smoothing starts at zero"),
    ("lab/rootcause.py", "demand_part = lead_time * sigma_d**2", "demand_part = sigma_d**2",
     "demand variance not scaled by lead time"),
    ("lab/pipeline.py", 'protect = lead_mean + cfg["review_period_weeks"]', "protect = lead_mean",
     "review period dropped from the protection interval"),
]


def scratch_parent():
    """A parent for the copies that lies outside the home directory, so no repository above it is found."""
    base = Path(tempfile.gettempdir()).resolve()
    if not base.is_relative_to(Path.home().resolve()):
        return None
    p = subprocess.run(["getconf", "DARWIN_USER_TEMP_DIR"], capture_output=True, text=True)
    alt = Path(p.stdout.strip()).resolve() if p.returncode == 0 and p.stdout.strip() else None
    if alt is None or alt.is_relative_to(Path.home().resolve()):
        sys.exit("no temp directory outside the home directory is available")
    return str(alt)


def suite_in(d):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider"],
                       cwd=d, env=env, capture_output=True, text=True)
    return p.returncode


def copy_repo(parent, name, edit=None):
    d = Path(parent) / name
    shutil.copytree(ROOT, d, ignore=SKIP)
    if edit:
        rel, old, new = edit
        f = d / rel
        f.write_text(f.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
    return d


def main():
    work = tempfile.mkdtemp(prefix="mutants-", dir=scratch_parent())
    print("work dir", work)
    if Path(work).resolve().is_relative_to(Path.home().resolve()):
        shutil.rmtree(work)
        sys.exit("work dir is inside the home directory")
    killed = 0
    try:
        rc = suite_in(copy_repo(work, "control"))
        if rc != 0:
            print("RED control: the unedited copy fails its own tests (rc %d)" % rc)
            return 1
        print("control    green")
        for i, (rel, old, new, label) in enumerate(MUTANTS, 1):
            n = (ROOT / rel).read_text(encoding="utf-8").count(old)
            if n != 1:
                print("NOT APPLIED m%d %s: old text found %d times, want 1 (%s)" % (i, rel, n, label))
                continue
            rc = suite_in(copy_repo(work, "m%d" % i, (rel, old, new)))
            ok = rc == 1  # 1 = tests failed; any other code is not a kill
            killed += ok
            print("%-8s m%d %s: %s%s" % ("killed" if ok else "SURVIVED", i, rel, label,
                                          "" if ok else " (rc %d)" % rc))
    finally:
        shutil.rmtree(work)
    print("mutants killed %d/%d" % (killed, len(MUTANTS)))
    return 0 if killed == len(MUTANTS) else 1


if __name__ == "__main__":
    sys.exit(main())

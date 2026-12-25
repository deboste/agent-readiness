"""Reproduce one unittest locally on demand, retaining every failure."""

import argparse
import os
import platform
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def context() -> tuple[str, str, str]:
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT):
        revision = ""
    return revision, platform.platform(), sys.version


def intermittent(before: tuple[str, str, str], after: tuple[str, str, str], results: list[str]) -> bool:
    return bool(before[0]) and before == after and "fail" in results and "pass" in results


def run_test(case: str) -> str:
    run = subprocess.run(
        [sys.executable, "-m", "unittest", "-v", case.removeprefix("tests.")],
        env={**os.environ, "PYTHONPATH": str(ROOT / "tests")},
        cwd=ROOT,
        stderr=subprocess.STDOUT,
        stdout=subprocess.PIPE,
        text=True,
        errors="replace",
    )
    print(run.stdout, end="", flush=True)
    if not re.search(r"^Ran 1 test in ", run.stdout, re.M) or "skipped=" in run.stdout:
        return "inconclusive"
    if run.returncode == 0:
        return "pass"
    return "fail" if re.search(r"^(FAIL|ERROR): test", run.stdout, re.M) else "inconclusive"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="One fully qualified unittest method")
    args = parser.parse_args()
    if not re.fullmatch(r"tests\.test_\w+\.\w+\.test_\w+", args.case):
        parser.error("Expected tests.test_module.Class.test_method")
    before = context()
    print(args.case, *before, flush=True)
    results = [run_test(args.case) for _ in range(2)]
    after = context()
    if intermittent(before, after, results):
        print("Inconsistent results. Preserve the first failure and check the environment.")
    elif before != after or not before[0]:
        print("Working tree changed or uncommitted. Results cannot establish intermittency.")
    return int(results != ["pass", "pass"])


if __name__ == "__main__":
    sys.exit(main())

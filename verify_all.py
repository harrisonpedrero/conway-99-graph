"""Master verification runner for all proofs and certificates in this repository."""
from argparse import ArgumentParser
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent

CHECKS: list[tuple[str, str, bool]] = [
    ("00", "verifiers/check_preliminaries.py", False),
    ("01a", "verifiers/recognize_84.py", False),
    ("01b", "verifiers/recognize_82_83.py", False),
    ("02", "verifiers/verify_231_svd.py", False),
    ("03", "verifiers/verify_exterior60.py", False),
    ("04", "verifiers/verify_orientations_and_partitions.py", False),
    ("05", "verifiers/verify_ranks_f3_f7.py", False),
    ("06", "verifiers/verify_packing_and_rigidity.py", True),
    ("07", "verifiers/verify_naked_squares.py", True),
    ("08", "verifiers/verify_15_cocliques.py", False),
    ("09", "verifiers/verify_literature_controls.py", False),
]


def run_suite(full: bool) -> int:
    mode = "full" if full else "fast"
    print(f"Running Conway 99-graph verification suite (mode={mode})...\n")
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    t0 = perf_counter()
    failures = 0

    for tag, rel_path, accepts_full in CHECKS:
        cmd = [sys.executable, "-B", str(ROOT / rel_path)]
        if full and accepts_full:
            cmd.append("--full")
        start = perf_counter()
        proc = subprocess.run(cmd, cwd=str(ROOT), env=env, text=True, capture_output=True)
        dt = perf_counter() - start
        summary = (proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else rel_path)
        if proc.returncode == 0:
            print(f"[{tag:>3}] PASS ({dt:5.2f}s)  {summary}")
        else:
            failures += 1
            print(f"[{tag:>3}] FAIL ({dt:5.2f}s)  {rel_path}")
            if proc.stdout:
                print(proc.stdout.rstrip())
            if proc.stderr:
                print(proc.stderr.rstrip())

    total = perf_counter() - t0
    print(f"\nCompleted {len(CHECKS)} checks in {total:.2f}s ({len(CHECKS) - failures} passed, {failures} failed).")
    return 1 if failures else 0


def main() -> None:
    parser = ArgumentParser(description="Run exact mathematical verifiers for Conway's 99-graph results.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--fast", action="store_true", help="Run default fast suite (< 30s).")
    group.add_argument("--full", action="store_true", help="Include C++20 5-trade exhaustion and 243-vertex hexagon counts.")
    args = parser.parse_args()
    raise SystemExit(run_suite(full=args.full))


if __name__ == "__main__":
    main()

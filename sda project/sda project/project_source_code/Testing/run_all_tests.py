"""
run_all_tests.py — Master Test Runner for SHRTMS
==================================================
Runs all test phases sequentially:
  1. Unit Tests   (AST_A3)
  2. GUI Tests    (Phase 5)
  3. Automation   (Phase 6)
  4. Execution    (Phase 7) — requires Flask app on localhost:5000
  5. Adequacy     (Phase 9)

Usage:
  python Testing/run_all_tests.py              # run all
  python Testing/run_all_tests.py --phase unit  # run specific phase
  python Testing/run_all_tests.py --skip-gui   # skip GUI tests (no server)
"""

import sys
import subprocess
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TEST_PHASES = {
    "unit": {
        "path": ROOT / "Test cases" / "AST_A3_SHRTMS",
        "label": "Unit Tests (AST_A3)",
        "files": ["test_shrtms.py"],
        "requires_server": False,
    },
    "gui": {
        "path": ROOT / "tests",
        "label": "GUI Tests (Phase 5)",
        "files": ["phase5_oracles/"],
        "requires_server": True,
    },
    "automation": {
        "path": ROOT / "Phase_6_Auto",
        "label": "Automation Tests (Phase 6)",
        "files": ["tests/"],
        "requires_server": True,
    },
    "execution": {
        "path": ROOT / "Phase_7_Execution",
        "label": "Execution Tests (Phase 7)",
        "files": ["tests/"],
        "requires_server": True,
    },
    "adequacy": {
        "path": ROOT / "Phase_9_Submission",
        "label": "Adequacy Tests (Phase 9)",
        "files": ["tests/"],
        "requires_server": True,
    },
}


def run_phase(phase_key, extra_args=None):
    phase = TEST_PHASES[phase_key]
    print(f"\n{'='*60}")
    print(f"  [{phase_key.upper()}] {phase['label']}")
    print(f"{'='*60}")

    cmd = ["python", "-m", "pytest", "-v", "--tb=short", "-q"]
    if extra_args:
        cmd.extend(extra_args)
    cmd.extend(str(phase["path"] / f) for f in phase["files"])

    result = subprocess.run(cmd, cwd=ROOT)
    status = "PASSED" if result.returncode == 0 else "FAILED"
    print(f"  [{phase_key.upper()}] {status} (exit={result.returncode})")
    return result.returncode


def main():
    parser = argparse.ArgumentParser(description="SHRTMS Master Test Runner")
    parser.add_argument("--phase", choices=list(TEST_PHASES.keys()), help="Run only this phase")
    parser.add_argument("--skip-gui", action="store_true", help="Skip tests requiring Flask server")
    parser.add_argument("--args", nargs=argparse.REMAINDER, help="Extra pytest arguments")
    args = parser.parse_args()

    results = {}

    if args.phase:
        phases = [args.phase]
    else:
        phases = list(TEST_PHASES.keys())

    for phase_key in phases:
        requires_server = TEST_PHASES[phase_key]["requires_server"]
        if requires_server and args.skip_gui:
            print(f"  SKIP: {phase_key} (requires server, --skip-gui set)")
            continue
        results[phase_key] = run_phase(phase_key, args.args)

    print(f"\n{'='*60}")
    print("  SUMMARY")
    print(f"{'='*60}")
    all_passed = True
    for k, v in results.items():
        symbol = "PASS" if v == 0 else "FAIL"
        all_passed = all_passed and v == 0
        print(f"  [{k.upper():12s}] {symbol}")
    print(f"{'='*60}")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())

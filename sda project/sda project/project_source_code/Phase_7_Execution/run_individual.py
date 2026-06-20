"""
run_individual.py - Phase 7 Execute Tests Individually
========================================================
Purpose:
    Runs each test file one at a time (individually) with logging.
    Demonstrates that tests work in isolation.

Phase 7 Requirement: Execute tests individually.
"""

import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger

BASE_DIR = Path(__file__).parent
LOG_DIR = BASE_DIR / "logs"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Individual test files to run
TEST_FILES = [
    "tests/test_auth.py",
    "tests/test_doctor.py",
    "tests/test_patient.py",
    "tests/test_lab.py",
    "tests/test_api.py",
]


def run_individual():
    """Run each test file individually with results."""
    log = setup_logger("Phase7_Individual")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    print("=" * 70)
    print("PHASE 7: INDIVIDUAL TEST EXECUTION")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)

    results = []
    total_start = time.time()

    for test_file in TEST_FILES:
        filepath = BASE_DIR / test_file
        if not filepath.exists():
            log.warning(f"File not found: {test_file}")
            continue

        print(f"\n{'-' * 70}")
        print(f">> Running individually: {test_file}")
        print(f"{'-' * 70}")

        start = time.time()
        result = subprocess.run(
            [sys.executable, "-m", "pytest", str(filepath), "-v", "--tb=short",
             "--no-header", "--disable-warnings"],
            capture_output=True, text=True, cwd=BASE_DIR,
        )
        elapsed = time.time() - start
        passed = result.returncode == 0

        status = "[PASS]" if passed else "[FAIL]"
        print(f"  Result: {status}  ({elapsed:.2f}s)")
        print(f"  Output:\n{result.stdout[:600]}...")

        results.append({
            "file": test_file,
            "passed": passed,
            "returncode": result.returncode,
            "elapsed": round(elapsed, 2),
        })

        # Save individual log
        log_file = LOG_DIR / f"individual_{test_file.replace('/', '_').replace('.py', '')}_{timestamp}.log"
        with open(log_file, "w") as f:
            f.write(result.stdout)
            if result.stderr:
                f.write("\n\nSTDERR:\n" + result.stderr)

    total_elapsed = time.time() - total_start
    passed_count = sum(1 for r in results if r["passed"])

    print("\n" + "=" * 70)
    print("INDIVIDUAL EXECUTION SUMMARY")
    print("=" * 70)
    for r in results:
        icon = "[PASS]" if r["passed"] else "[FAIL]"
        print(f"  {icon} {r['file']} — {r['elapsed']:.2f}s")
    print(f"\n  Passed: {passed_count}/{len(results)}")
    print(f"  Total time: {total_elapsed:.2f}s")
    print("=" * 70)

    return results


if __name__ == "__main__":
    run_individual()

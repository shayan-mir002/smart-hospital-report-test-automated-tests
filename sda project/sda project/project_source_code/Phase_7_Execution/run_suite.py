"""
run_suite.py - Phase 7 Execute Tests as a Suite
=================================================
Purpose:
    Runs all tests together as a complete suite with reporting.
    Tests assertions + logging + repeatability verification.

Phase 7 Requirements:
    - Execute tests as a suite
    - Use assertions and logs
    - Tests must be repeatable and stable (non-flaky)
"""

import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime
from utils.logger import setup_logger
from utils.flaky_detector import FlakyDetector

BASE_DIR = Path(__file__).parent
LOG_DIR = BASE_DIR / "logs"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def run_suite():
    """Run the full test suite with reporting."""
    log = setup_logger("Phase7_Suite")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    html_report = REPORT_DIR / f"phase7_suite_report_{timestamp}.html"
    junit_report = REPORT_DIR / f"phase7_suite_junit_{timestamp}.xml"

    print("=" * 70)
    print("PHASE 7: FULL SUITE EXECUTION")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Report:  {html_report}")
    print("=" * 70)

    start = time.time()
    result = subprocess.run(
        [
            sys.executable, "-m", "pytest",
            "tests/",
            "-v",
            "--tb=short",
            "--html=" + str(html_report),
            "--junitxml=" + str(junit_report),
            "--no-header",
        ],
        capture_output=True, text=True, cwd=BASE_DIR,
    )
    elapsed = time.time() - start
    passed = result.returncode == 0

    print(result.stdout)

    if result.stderr:
        for line in result.stderr.split("\n"):
            if "Warning" not in line:
                print(f"STDERR: {line}")

    print(f"\n{'-' * 70}")
    print(f"Suite execution finished in {elapsed:.2f}s")
    print(f"Result: {'ALL PASSED' if passed else 'SOME FAILED'}")
    print(f"HTML report: {html_report}")
    print(f"{'-' * 70}")

    return result.returncode


def verify_repeatability():
    """
    Phase 7: Verify tests are repeatable by running flaky detection.
    Runs each test file 3 times to confirm stability.
    """
    print("\n" + "=" * 70)
    print("PHASE 7: REPEATABILITY VERIFICATION")
    print("Running each test 3x to confirm non-flaky behavior")
    print("=" * 70)

    detector = FlakyDetector()
    test_paths = ["tests/test_auth.py", "tests/test_doctor.py",
                  "tests/test_lab.py", "tests/test_api.py"]

    all_results = detector.run_suite(test_paths, count=3)

    flaky = detector.get_flaky_tests(all_results)
    stable = detector.get_stable_tests(all_results)

    print(f"\nStable tests: {len(stable)}")
    print(f"Flaky tests:  {len(flaky)}")

    if flaky:
        print("\n⚠️  FLAKY TESTS DETECTED:")
        for f in flaky:
            print(f"  - {f}")
    else:
        print("\n✅ All tests are repeatable (non-flaky)!")

    return all_results


if __name__ == "__main__":
    run_suite()
    verify_repeatability()

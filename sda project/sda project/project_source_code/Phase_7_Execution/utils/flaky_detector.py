"""
flaky_detector.py - Phase 7 Flaky Test Detection
==================================================
Purpose:
    Runs tests multiple times to identify flaky (non-repeatable) tests.
    A test is "flaky" if it passes in some runs but fails in others.

Phase 7 Requirement: Tests must be repeatable and stable (non-flaky).
"""

import subprocess
import sys
import json
import time
from pathlib import Path
from datetime import datetime


class FlakyDetector:
    """
    Run specified tests N times and report flaky results.

    Usage:
        detector = FlakyDetector()
        results = detector.run_multiple("tests/test_invalid_login.py", count=5)
        detector.print_report(results)
    """

    def __init__(self, log_dir=None):
        self.log_dir = Path(log_dir or (Path(__file__).resolve().parent.parent / "logs"))
        self.log_dir.mkdir(parents=True, exist_ok=True)

    def run_multiple(self, test_path, count=3, pytest_args=None):
        """
        Run a test file multiple times.

        Args:
            test_path: Path to test file or directory
            count: Number of times to repeat
            pytest_args: Additional pytest arguments

        Returns: dict with per-run results and flakiness summary
        """
        base_args = ["-v", "--tb=line", "--no-header"]
        if pytest_args:
            base_args.extend(pytest_args)

        runs = []
        flaky = False

        for i in range(count):
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"\n  Run {i + 1}/{count} — {test_path} [{timestamp}]")

            start = time.time()
            result = subprocess.run(
                [sys.executable, "-m", "pytest", test_path] + base_args,
                capture_output=True, text=True, cwd=Path(__file__).resolve().parent.parent,
            )
            elapsed = time.time() - start
            passed = result.returncode == 0

            runs.append({
                "run": i + 1,
                "passed": passed,
                "returncode": result.returncode,
                "elapsed": round(elapsed, 2),
                "output": result.stdout,
                "errors": result.stderr,
            })

            status = "PASS" if passed else "FAIL"
            print(f"  Result: {status} ({elapsed:.1f}s)")

        # Determine flakiness
        pass_count = sum(1 for r in runs if r["passed"])
        fail_count = count - pass_count
        flaky = 0 < pass_count < count

        return {
            "test_path": str(test_path),
            "run_count": count,
            "pass_count": pass_count,
            "fail_count": fail_count,
            "flaky": flaky,
            "stability": f"{pass_count}/{count}",
            "runs": runs,
        }

    def print_report(self, results):
        """Print a human-readable flaky detection report."""
        print("\n" + "=" * 60)
        print("FLAKY TEST DETECTION REPORT")
        print("=" * 60)
        print(f"  Test:       {results['test_path']}")
        print(f"  Runs:       {results['run_count']}")
        print(f"  Passes:     {results['pass_count']}")
        print(f"  Failures:   {results['fail_count']}")
        print(f"  Stability:  {results['stability']}")
        print(f"  Flaky:      {'YES' if results['flaky'] else 'NO'}")
        print("=" * 60)

    def run_suite(self, test_paths, count=3):
        """
        Run multiple test files and return combined report.
        """
        all_results = []
        for path in test_paths:
            results = self.run_multiple(path, count)
            all_results.append(results)
            self.print_report(results)
        return all_results

    def get_stable_tests(self, all_results):
        """Return list of test paths that are stable (non-flaky)."""
        return [r["test_path"] for r in all_results if not r["flaky"]]

    def get_flaky_tests(self, all_results):
        """Return list of flaky test paths."""
        return [r["test_path"] for r in all_results if r["flaky"]]

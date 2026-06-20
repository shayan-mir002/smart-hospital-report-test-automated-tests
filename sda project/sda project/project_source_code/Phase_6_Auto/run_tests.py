#!/usr/bin/env python3
"""
run_tests.py - Phase 6 Test Runner
====================================
Purpose:
    Orchestrates test execution with options for:
    - Running specific test categories (web/api/all)
    - Generating reports (HTML/JUnit/JSON)
    - Retry on failure
    - Screenshot capture on failure

Usage:
    python run_tests.py                     # Run all tests
    python run_tests.py --web              # Web UI tests only
    python run_tests.py --api              # API tests only
    python run_tests.py --report           # Generate reports
    python run_tests.py --marker negative  # Negative tests only
"""

import sys
import subprocess
import argparse
from pathlib import Path
from config.settings import REPORT_DIR, REPORT_FILE, JUNIT_REPORT


def parse_args():
    parser = argparse.ArgumentParser(
        description="Phase 6: Automation Implementation Test Runner"
    )
    parser.add_argument("--web", action="store_true", help="Run web UI tests only")
    parser.add_argument("--api", action="store_true", help="Run API tests only")
    parser.add_argument(
        "--marker", type=str, default=None,
        help="Run tests matching a specific marker (e.g., 'negative', 'positive')"
    )
    parser.add_argument(
        "--report", action="store_true",
        help="Generate HTML/JUnit/JSON reports"
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true",
        help="Verbose output"
    )
    parser.add_argument(
        "--no-header", action="store_true",
        help="Suppress pytest header"
    )
    return parser.parse_args()


def build_pytest_args(args):
    """Build pytest argument list based on parsed flags."""
    pytest_args = ["-v"] if args.verbose else []

    if args.no_header:
        pytest_args.append("--no-header")

    if args.report:
        pytest_args.extend([
            "--html=" + str(REPORT_FILE),
            "--junitxml=" + str(JUNIT_REPORT),
        ])

    if args.web and args.api:
        pytest_args.extend(["-m", "web or api"])
    elif args.web:
        pytest_args.append("-m web")
    elif args.api:
        pytest_args.append("-m api")

    if args.marker:
        pytest_args.extend(["-m", args.marker])

    pytest_args.append("tests/")

    return pytest_args


def main():
    args = parse_args()
    pytest_args = build_pytest_args(args)

    print("=" * 60)
    print("Phase 6: Automation Implementation — Test Runner")
    print("=" * 60)
    print(f"  Working directory: {Path.cwd()}")
    print(f"  Report directory:  {REPORT_DIR}")
    print(f"  Pytest args:       {' '.join(pytest_args)}")
    print("-" * 60)

    result = subprocess.run(
        [sys.executable, "-m", "pytest"] + pytest_args,
        cwd=Path(__file__).parent,
    )

    print("-" * 60)
    if result.returncode == 0:
        print("Result: ALL TESTS PASSED")
    else:
        print(f"Result: SOME TESTS FAILED (exit code {result.returncode})")
    print("=" * 60)

    return result.returncode


if __name__ == "__main__":
    sys.exit(main())

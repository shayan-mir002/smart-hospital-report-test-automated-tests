#!/usr/bin/env python3
"""
run_tests.py - Phase 7: Test Execution & Automation Runner
=============================================================
Phase 7 Requirements:
    - Execute tests individually or as a suite
    - Use assertions and logs
    - Tests must be repeatable and stable (non-flaky)

Usage:
    python run_tests.py              → Full suite + repeatability check
    python run_tests.py --individual → Run each test file individually
    python run_tests.py --suite      → Run all tests as a suite
    python run_tests.py --flaky      → Flaky detection (3x repeat)
    python run_tests.py --all        → Individual + Suite + Flaky check
"""

import sys
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Phase 7: Test Execution & Automation"
    )
    parser.add_argument("--individual", action="store_true",
                        help="Run each test file individually")
    parser.add_argument("--suite", action="store_true",
                        help="Run all tests as a suite")
    parser.add_argument("--flaky", action="store_true",
                        help="Flaky detection (3x repeat per test)")
    parser.add_argument("--all", action="store_true",
                        help="Run all: individual + suite + flaky check")
    parser.add_argument("-v", "--verbose", action="store_true", default=True)

    args = parser.parse_args()

    # Default: run suite if no flags given
    if not any([args.individual, args.suite, args.flaky, args.all]):
        args.suite = True

    print("=" * 60)
    print("  PHASE 7: TEST EXECUTION & AUTOMATION")
    print("=" * 60)

    if args.individual or args.all:
        from run_individual import run_individual
        print("\n>>> RUNNING TESTS INDIVIDUALLY <<<\n")
        run_individual()

    if args.suite or args.all:
        from run_suite import run_suite
        print("\n>>> RUNNING FULL TEST SUITE <<<\n")
        run_suite()

    if args.flaky or args.all:
        from run_suite import verify_repeatability
        print("\n>>> VERIFYING REPEATABILITY <<<\n")
        verify_repeatability()

    print("\n" + "=" * 70)
    print("  PHASE 7 COMPLETE")
    print("=" * 70)
    return 0


if __name__ == "__main__":
    sys.exit(main())

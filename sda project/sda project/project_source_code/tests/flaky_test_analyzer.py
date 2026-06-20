"""
flaky_test_analyzer.py - Phase 8: Flaky Test Detection and Analysis

This script:
    1. Runs selected tests multiple times (--count parameter)
    2. Detects which tests are flaky (pass sometimes, fail sometimes)
    3. Generates a flaky test report

Usage:
    python flaky_test_analyzer.py
    python flaky_test_analyzer.py --count 5 --file ../tests/test_admin.py
"""

import subprocess
import sys
import argparse
import time
from collections import defaultdict


def run_test(test_path, verbose=False):
    """Run a single test file and return (passed_count, failed_count, output)"""
    cmd = ["python", "-m", "pytest", test_path, "-v", "--tb=line",
           "--no-header", "-q"]
    
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    output = result.stdout + result.stderr
    
    passed = output.count("PASSED")
    failed = output.count("FAILED")
    errors = output.count("ERRORS")
    
    if verbose:
        print(output[-500:])  # Print last 500 chars
    
    return passed, failed + errors, output


def analyze_flaky_tests(test_files, count=3):
    """
    Run each test file multiple times and detect flaky tests.
    
    A test is considered FLAKY if it passes in some runs and fails in others.
    """
    print("=" * 60)
    print("Phase 8: Flaky Test Analyzer")
    print("=" * 60)
    print(f"\nRunning each test file {count} times...")
    print("Flaky = passes sometimes, fails sometimes\n")
    
    all_results = {}
    
    for test_file in test_files:
        print(f"\n--- Analyzing: {test_file} ---")
        file_results = []
        
        for i in range(count):
            print(f"  Run {i+1}/{count}...", end=" ", flush=True)
            passed, failed, output = run_test(test_file)
            file_results.append({
                "run": i + 1,
                "passed": passed,
                "failed": failed,
                "output": output
            })
            if failed == 0:
                print(f"✅ {passed} passed")
            else:
                print(f"⚠️  {passed} passed, {failed} failed")
            time.sleep(1)  # Brief pause between runs
        
        all_results[test_file] = file_results
    
    return all_results


def generate_report(results, count):
    """Generate a human-readable flaky test report"""
    print("\n\n")
    print("=" * 60)
    print("FLAKY TEST ANALYSIS REPORT")
    print("=" * 60)
    
    total_flaky = 0
    total_stable = 0
    
    for test_file, runs in results.items():
        print(f"\n📁 File: {test_file}")
        print("-" * 40)
        
        # Count pass/fail across runs
        first_failures = None
        for run in runs:
            if first_failures is None:
                first_failures = run["failed"]
            elif run["failed"] != first_failures:
                # Different results across runs = FLAKY
                pass
        
        # Check if any test passes in one run and fails in another
        # by looking at the detailed output
        
        # Extract individual test results from output
        test_results = defaultdict(list)  # test_name -> [pass(1)/fail(0)]
        
        for run in runs:
            output = run["output"]
            for line in output.split("\n"):
                if line.strip().startswith("test_"):
                    parts = line.strip().split()
                    test_name = parts[0].split("::")[-1] if "::" in parts[0] else parts[0]
                    if parts[-1] == "PASSED":
                        test_results[test_name].append(1)
                    elif parts[-1] == "FAILED":
                        test_results[test_name].append(0)
        
        flaky_in_file = 0
        stable_in_file = 0
        
        for test_name, results_list in sorted(test_results.items()):
            if len(results_list) < count:
                continue
            
            some_pass = any(r == 1 for r in results_list)
            some_fail = any(r == 0 for r in results_list)
            
            if some_pass and some_fail:
                flaky_in_file += 1
                total_flaky += 1
                print(f"  ❌ FLAKY: {test_name}")
                print(f"     Results: {results_list} (1=pass, 0=fail)")
                
                # Suggest fix
                print(f"     🔧 Fix: Check for time.sleep or element overlap")
                print(f"           Use click_safe() and wait_for_url_contains()")
            else:
                stable_in_file += 1
                total_stable += 1
        
        if flaky_in_file == 0:
            print(f"  ✅ All {stable_in_file} tests are STABLE")
        else:
            print(f"  ⚠️  {flaky_in_file} flaky, {stable_in_file} stable")
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"  Total tests analyzed: {total_flaky + total_stable}")
    print(f"  ✅ Stable tests:      {total_stable}")
    print(f"  ❌ Flaky tests:       {total_flaky}")
    
    if total_flaky > 0:
        print("\n🔧 Recommended Fixes:")
        print("  1. Replace time.sleep() with WebDriverWait")
        print("  2. Use click_safe() instead of element.click()")
        print("  3. Add clean_session fixture for test isolation")
        print("  4. Use wait_for_url_contains() instead of assert in URL")
        print("  5. Reduce implicit_wait from 10s to 5s for faster failure")
    
    return total_flaky


def main():
    parser = argparse.ArgumentParser(description="Phase 8: Flaky Test Analyzer")
    parser.add_argument("--count", type=int, default=3,
                        help="Number of times to run each test (default: 3)")
    parser.add_argument("--file", type=str, default=None,
                        help="Specific test file to analyze")
    parser.add_argument("--verbose", action="store_true",
                        help="Show detailed output")
    
    args = parser.parse_args()
    
    # Test files to analyze
    if args.file:
        test_files = [args.file]
    else:
        test_files = [
            "../tests/test_authentication.py",
            "../tests/test_admin.py",
            "../tests/test_navigation.py",
            "../tests/test_patient.py",
            "../tests/test_doctor.py",
            "../tests/test_labtech.py",
            "../tests/test_forms.py",
            "../tests/test_advanced_scenarios.py",
        ]
    
    # Run analysis
    results = analyze_flaky_tests(test_files, count=args.count)
    
    # Generate report
    total_flaky = generate_report(results, args.count)
    
    # Return exit code
    return 1 if total_flaky > 0 else 0


if __name__ == "__main__":
    sys.exit(main())

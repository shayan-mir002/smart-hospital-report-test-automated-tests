"""
Phase 8 — Flaky Test Analyzer
==============================
Detects flaky tests by running them multiple times.
A test is FLAKY if it passes in some runs and fails in others.

Usage:
    python flaky_test_analyzer.py
    python flaky_test_analyzer.py --count 5 --file test_auth.py
"""

import subprocess, sys, argparse, time, json, os
from collections import defaultdict
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(BASE, 'reports')
os.makedirs(REPORTS, exist_ok=True)

def run_test(test_path, verbose=False):
    cmd = [sys.executable, '-m', 'pytest', test_path, '-v', '--tb=line', '--no-header', '-q']
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    output = result.stdout + result.stderr
    passed = output.count('PASSED')
    failed = output.count('FAILED') + output.count('ERRORS')
    if verbose:
        print(output[-500:])
    return passed, failed, output

def analyze_flaky_tests(test_files, count=3):
    print('=' * 60)
    print('Phase 8: Flaky Test Detection & Analysis')
    print('=' * 60)
    print(f'\nRunning each test file {count} times...')
    print('FLAKY = passes in some runs, fails in others\n')

    all_results = {}
    for test_file in test_files:
        print(f'\n--- Analyzing: {test_file} ---')
        file_results = []
        for i in range(count):
            print(f'  Run {i+1}/{count}...', end=' ', flush=True)
            passed, failed, output = run_test(test_file)
            file_results.append({'run': i+1, 'passed': passed, 'failed': failed, 'output': output})
            print(f'{"✅" if failed==0 else "⚠️"}  {passed} passed, {failed} failed')
            time.sleep(0.5)
        all_results[test_file] = file_results
    return all_results

def generate_report(results, count):
    print('\n\n' + '=' * 60)
    print('FLAKY TEST ANALYSIS REPORT')
    print('=' * 60)
    total_flaky = 0
    total_stable = 0

    report_data = {'generated_at': datetime.now().isoformat(), 'files': {}}

    for test_file, runs in results.items():
        print(f'\n📁 File: {test_file}')
        print('-' * 40)
        test_results = defaultdict(list)
        for run in runs:
            output = run['output']
            for line in output.split('\n'):
                line = line.strip()
                if line.startswith('test_'):
                    parts = line.split()
                    tn = parts[0].split('::')[-1] if '::' in parts[0] else parts[0]
                    if parts[-1] == 'PASSED':
                        test_results[tn].append(1)
                    elif parts[-1] == 'FAILED':
                        test_results[tn].append(0)

        flaky_in_file = 0
        stable_in_file = 0
        file_tests = {}

        for test_name, rlist in sorted(test_results.items()):
            if len(rlist) < count:
                continue
            some_pass = any(r == 1 for r in rlist)
            some_fail = any(r == 0 for r in rlist)
            is_flaky = some_pass and some_fail
            if is_flaky:
                flaky_in_file += 1
                total_flaky += 1
                print(f'  ❌ FLAKY: {test_name} -> results: {rlist}')
                print(f'     🔧 Cause: Timing / element overlap / network delay')
                print(f'     🔧 Fix: Add WebDriverWait, use JS click, add retry')
            else:
                stable_in_file += 1
                total_stable += 1
            file_tests[test_name] = {'results': rlist, 'flaky': is_flaky}

        if flaky_in_file == 0:
            print(f'  ✅ All {stable_in_file} tests are STABLE')
        else:
            print(f'  ⚠️  {flaky_in_file} flaky, {stable_in_file} stable')

        report_data['files'][test_file] = {
            'flaky_count': flaky_in_file, 'stable_count': stable_in_file, 'tests': file_tests
        }

    print('\n' + '=' * 60)
    print('SUMMARY')
    print('=' * 60)
    print(f'  Total tests analyzed: {total_flaky + total_stable}')
    print(f'  ✅ Stable tests:      {total_stable}')
    print(f'  ❌ Flaky tests:       {total_flaky}')

    if total_flaky > 0:
        print('\n🔧 Recommended Fixes:')
        print('  1. Replace time.sleep() with WebDriverWait (explicit waits)')
        print('  2. Use execute_script("arguments[0].click()") for overlapped elements')
        print('  3. Add clean_session fixture for test isolation')
        print('  4. Use wait_for_url_contains() instead of assert in URL')
        print('  5. Reduce implicit_wait for faster failure detection')
    else:
        print('\n✅ All tests are stable — no flaky tests detected')

    report_path = os.path.join(REPORTS, f'flaky_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json')
    with open(report_path, 'w') as f:
        json.dump(report_data, f, indent=2)
    print(f'\nReport saved: {report_path}')
    return total_flaky

def main():
    parser = argparse.ArgumentParser(description='Phase 8: Flaky Test Analyzer')
    parser.add_argument('--count', type=int, default=3, help='Runs per test (default: 3)')
    parser.add_argument('--file', type=str, default=None, help='Specific test file')
    args = parser.parse_args()

    test_files = [args.file] if args.file else [
        os.path.join('..', 'tests', 'phase5_oracles', f)
        for f in ['test_authentication.py', 'test_admin.py', 'test_navigation.py',
                  'test_patient.py', 'test_doctor.py', 'test_labtech.py',
                  'test_forms.py', 'test_advanced_scenarios.py']
    ]

    results = analyze_flaky_tests(test_files, count=args.count)
    total_flaky = generate_report(results, args.count)
    return 1 if total_flaky > 0 else 0

if __name__ == '__main__':
    sys.exit(main())

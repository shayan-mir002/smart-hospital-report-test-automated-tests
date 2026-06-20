#!/usr/bin/env python3
"""Phase 9 Final — Master Test Runner: executes ALL phases 5+6+7+8+9"""

import os, sys, json, time, subprocess, importlib.util
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P9 = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(P9, 'reports')
os.makedirs(REPORTS, exist_ok=True)

final_results = {
    'project': 'SHRTMS — Smart Hospital Report Test Management System',
    'course': 'SE4343 Automated Software Testing',
    'timestamp': datetime.now().isoformat(),
    'phases': {},
    'overall': {'passed': 0, 'failed': 0, 'total': 0, 'duration': 0}
}

def run_pytest(path, label, junit_name):
    print(f'\n{"="*60}')
    print(f'  Running {label}...')
    print(f'{"="*60}')
    start = time.time()
    xml_path = os.path.join(REPORTS, junit_name)
    result = subprocess.run(
        [sys.executable, '-m', 'pytest', path, '-v', f'--junitxml={xml_path}',
         '--tb=short', '--disable-warnings'],
        capture_output=True, text=True, cwd=BASE
    )
    dur = time.time() - start
    print(result.stdout[-1000:] if len(result.stdout) > 1000 else result.stdout)
    passed = result.stdout.count('PASSED')
    failed = result.stdout.count('FAILED')
    errors = result.stdout.count('ERRORS')
    return {'passed': passed, 'failed': failed + errors, 'total': passed + failed + errors, 'duration': round(dur, 2), 'output': result.stdout, 'returncode': result.returncode}

def run_script(script_path, label):
    print(f'\n{"="*60}')
    print(f'  Running {label}...')
    print(f'{"="*60}')
    start = time.time()
    result = subprocess.run([sys.executable, script_path], capture_output=True, text=True, cwd=BASE)
    dur = time.time() - start
    print(result.stdout[-1000:] if len(result.stdout) > 1000 else result.stdout)
    passed = result.stdout.count('[PASS]')
    failed = result.stdout.count('[FAIL]')
    return {'passed': passed, 'failed': failed, 'total': passed + failed, 'duration': round(dur, 2)}

def run_phase5():
    print('\n--- Phase 5: Oracle-Based GUI Tests ---')
    return run_pytest(os.path.join('tests', 'phase5_oracles'), 'Phase 5 Oracle Tests', 'phase5-results.xml')

def run_phase6():
    print('\n--- Phase 6: Auto Tests ---')
    p6_tests = os.path.join('Phase_6_Auto', 'tests')
    if os.path.exists(os.path.join(BASE, p6_tests)):
        return run_pytest(p6_tests, 'Phase 6 Automation Tests', 'phase6-results.xml')
    return {'passed': 0, 'failed': 0, 'total': 0, 'duration': 0, 'note': 'No tests directory'}

def run_phase7():
    print('\n--- Phase 7: Assertions + Logging Tests ---')
    return run_pytest(os.path.join('Phase_7_Execution', 'tests'), 'Phase 7 Execution Tests', 'phase7-results.xml')

def run_phase8():
    print('\n--- Phase 8: CI/CD Pipeline Tests ---')
    return run_script(os.path.join('Phase_8_CI', 'run_ci_tests.py'), 'Phase 8 CI Tests')

def run_phase9():
    print('\n--- Phase 9: Final Validation Tests ---')
    return run_pytest(os.path.join('Phase_9_Submission', 'tests'), 'Phase 9 Final Tests', 'phase9-results.xml')

print('='*60)
print('  SHRTMS — MASTER TEST EXECUTION (Phase 5+6+7+8+9)')
print('  SE4343 Automated Software Testing')
print('='*60)

overall_passed = 0
overall_failed = 0
overall_total = 0
overall_duration = 0

phases = {
    'Phase 5 (Oracle GUI Tests)': run_phase5,
    'Phase 6 (Automation)': run_phase6,
    'Phase 7 (Assertions/Logging)': run_phase7,
    'Phase 8 (CI/CD Pipeline)': run_phase8,
    'Phase 9 (Final Validation)': run_phase9,
}

for label, fn in phases.items():
    res = fn()
    final_results['phases'][label] = res
    overall_passed += res['passed']
    overall_failed += res['failed']
    overall_total += res['total']
    overall_duration += res['duration']

final_results['overall'] = {
    'passed': overall_passed,
    'failed': overall_failed,
    'total': overall_total,
    'duration': round(overall_duration, 2)
}

print(f'\n{"="*60}')
print('  FINAL AGGREGATED RESULTS')
print(f'{"="*60}')
print(f'  Total Tests : {overall_total}')
print(f'  Passed      : {overall_passed}')
print(f'  Failed      : {overall_failed}')
print(f'  Duration    : {overall_duration:.1f}s')
print(f'  Pass Rate   : {overall_passed/overall_total*100:.1f}%' if overall_total > 0 else '  No tests')
print(f'{"="*60}')

with open(os.path.join(REPORTS, 'final-summary.json'), 'w') as f:
    json.dump(final_results, f, indent=2)
print(f'\nSummary saved to {os.path.join(REPORTS, "final-summary.json")}')

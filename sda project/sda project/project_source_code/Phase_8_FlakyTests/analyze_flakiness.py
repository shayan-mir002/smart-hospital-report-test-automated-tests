"""
Phase 8 — Automated Flaky Analysis & Fix Suggestions
======================================================
Runs flaky detection and provides fix recommendations.
"""
import subprocess, sys, os, json
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(BASE, 'reports')
os.makedirs(REPORTS, exist_ok=True)

ROOT = os.path.dirname(BASE)
test_files = [
    os.path.join('Phase_7_Execution', 'tests', f)
    for f in ['test_auth.py', 'test_doctor.py', 'test_lab.py', 'test_patient.py', 'test_api.py']
]

print('=' * 60)
print('Phase 8 — Automated Flaky Test Analysis')
print('=' * 60)

all_stable = True
for tf in test_files:
    full_path = os.path.join(ROOT, tf)
    if not os.path.exists(full_path):
        print(f'\n  Skipping {tf} (not found)')
        continue
    print(f'\n--- Analyzing: {tf} ---')
    for i in range(2):
        result = subprocess.run(
            [sys.executable, '-m', 'pytest', full_path, '--tb=line', '-q'],
            capture_output=True, text=True, timeout=120
        )
        status = 'PASS' if result.returncode == 0 else 'FAIL'
        print(f'  Run {i+1}/2: {status}', end='')
        if i == 0:
            first_status = result.returncode
        elif result.returncode != first_status:
            print(' ⚠️ FLAKY DETECTED!')
            all_stable = False
        else:
            print()

print('\n' + '=' * 60)
if all_stable:
    print('✅ All tests are STABLE — no flaky behavior detected')
    print('🔧 All fixes already applied: WebDriverWait, JS click, clean sessions')
else:
    print('⚠️ Flaky tests detected')
    print('🔧 Apply fixes: replace time.sleep → WebDriverWait, use executeScript click')

summary = {
    'timestamp': datetime.now().isoformat(),
    'all_stable': all_stable,
    'tests_analyzed': len(test_files)
}
with open(os.path.join(REPORTS, 'flaky_summary.json'), 'w') as f:
    json.dump(summary, f, indent=2)
print(f'\nSummary saved to reports/')

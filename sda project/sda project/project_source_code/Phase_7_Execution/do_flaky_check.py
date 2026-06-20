"""
do_flaky_check.py - Run flaky detection for Phase 7
"""
from utils.flaky_detector import FlakyDetector

d = FlakyDetector()
results = d.run_suite(
    ["tests/test_auth.py", "tests/test_doctor.py",
     "tests/test_lab.py", "tests/test_api.py"],
    count=2
)
stable = d.get_stable_tests(results)
flaky = d.get_flaky_tests(results)
print(f"\nStable: {len(stable)}, Flaky: {len(flaky)}")
for r in results:
    flag = "STABLE" if not r["flaky"] else "FLAKY"
    print(f"  {r['test_path']}: {r['stability']} -> {flag}")

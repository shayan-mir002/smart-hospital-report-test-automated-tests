"""
report_utils.py - Test Report Generation
==========================================
Purpose:
    Generates HTML, JUnit XML, and JSON test reports.
    Integrates with pytest to produce structured output.

Guideline:
    - Reports go to config.settings.REPORT_DIR
    - Supports multiple output formats
"""

import json
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from config.settings import REPORT_DIR


def generate_html_report(test_results, output_path=None):
    """
    Generate a simple HTML test report.

    Args:
        test_results: list of dicts with keys:
            name, status (pass/fail/error), duration, error_message

    Oracle Type: Documentation / Traceability
    Why: Provides human-readable evidence of test execution.
    """
    output_path = output_path or (REPORT_DIR / "phase6_test_report.html")

    passed = sum(1 for t in test_results if t["status"] == "pass")
    failed = sum(1 for t in test_results if t["status"] == "fail")
    total = len(test_results)

    rows = ""
    for t in test_results:
        color = "green" if t["status"] == "pass" else "red"
        error = f"<pre>{t.get('error_message', '')}</pre>" if t.get("error_message") else ""
        rows += (
            f"<tr style='color:{color}'>"
            f"<td>{t['name']}</td>"
            f"<td>{t['status'].upper()}</td>"
            f"<td>{t.get('duration', 0):.2f}s</td>"
            f"<td>{error}</td>"
            f"</tr>\n"
        )

    html = f"""<!DOCTYPE html>
<html>
<head><title>Phase 6 - Test Report</title></head>
<body>
<h1>Phase 6: Automation Test Report</h1>
<p>Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
<p>Passed: {passed} / {total} | Failed: {failed}</p>
<table border='1' cellpadding='8'>
<tr><th>Test Name</th><th>Status</th><th>Duration</th><th>Error</th></tr>
{rows}
</table>
</body>
</html>"""

    output_path.write_text(html, encoding="utf-8")
    return output_path


def generate_junit_xml(test_results, output_path=None):
    """
    Generate JUnit-compatible XML report for CI integration.

    Oracle Type: Documentation / Traceability
    Why: CI systems (Jenkins, GitLab) consume JUnit XML natively.
    """
    output_path = output_path or (REPORT_DIR / "phase6_junit_report.xml")

    testsuite = ET.Element("testsuite", name="Phase6_Automation")
    testsuite.set("tests", str(len(test_results)))
    testsuite.set("failures", str(sum(1 for t in test_results if t["status"] == "fail")))

    for t in test_results:
        tc = ET.SubElement(
            testsuite, "testcase",
            name=t["name"],
            time=f"{t.get('duration', 0):.3f}",
        )
        if t["status"] == "fail":
            failure = ET.SubElement(tc, "failure")
            failure.text = t.get("error_message", "Unknown error")

    tree = ET.ElementTree(testsuite)
    tree.write(str(output_path), encoding="utf-8", xml_declaration=True)
    return output_path


def generate_json_report(test_results, output_path=None):
    """
    Generate JSON test report for programmatic consumption.

    Oracle Type: Documentation / Traceability
    """
    output_path = output_path or (REPORT_DIR / "phase6_report.json")

    report = {
        "phase": "Phase 6 - Automation Implementation",
        "timestamp": datetime.now().isoformat(),
        "summary": {
            "total": len(test_results),
            "passed": sum(1 for t in test_results if t["status"] == "pass"),
            "failed": sum(1 for t in test_results if t["status"] == "fail"),
        },
        "results": test_results,
    }

    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return output_path


def generate_all_reports(test_results):
    """
    Convenience: generate HTML + JUnit + JSON reports in one call.
    """
    paths = {
        "html": generate_html_report(test_results),
        "junit": generate_junit_xml(test_results),
        "json": generate_json_report(test_results),
    }
    return paths

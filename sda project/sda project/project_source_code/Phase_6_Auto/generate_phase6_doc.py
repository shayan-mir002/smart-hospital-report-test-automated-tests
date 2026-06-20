"""
generate_phase6_doc.py - Generate Phase 6 Word Document
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCR_DIR = os.path.join(BASE_DIR, "screenshots")
DOC_PATH = os.path.join(BASE_DIR, "Phase6_Automation_Implementation.docx")

doc = Document()

# ── Title ──
title = doc.add_heading("Phase 6: Automation Implementation", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph("Smart Hospital Report Test Management System (SHRTMS)")
doc.add_paragraph("")

# ── Section 1: Overview ──
doc.add_heading("1. Overview", level=1)
doc.add_paragraph(
    "Phase 6 implements a comprehensive automation testing framework for the SHRTMS "
    "application. The framework is built using Python, Selenium WebDriver for browser "
    "automation, Python requests for API testing, and pytest as the test runner."
)
doc.add_paragraph("")

# ── Section 2: Architecture ──
doc.add_heading("2. Framework Architecture", level=1)
doc.add_paragraph(
    "The Phase 6 automation framework follows a modular structure with clear separation "
    "of concerns:"
)

table = doc.add_table(rows=6, cols=2)
table.style = "Light Grid Accent 1"
table.alignment = WD_TABLE_ALIGNMENT.CENTER
cells = [
    ("Layer", "Description"),
    ("config/", "Centralized configuration (URLs, credentials, timeouts, scenarios)"),
    ("utils/", "Reusable helper modules (web_utils, api_utils, db_utils, report_utils)"),
    ("tests/", "Test cases organized by feature area"),
    ("test_data/", "JSON data files (users, test cases)"),
    ("reports/", "Generated test reports (HTML, JUnit XML, JSON)"),
]
for i, (c1, c2) in enumerate(cells):
    table.rows[i].cells[0].text = c1
    table.rows[i].cells[1].text = c2
doc.add_paragraph("")

# ── Section 3: Test Categories ──
doc.add_heading("3. Test Categories", level=1)
doc.add_paragraph("The framework includes 27 tests across 6 test files:")

test_table = doc.add_table(rows=7, cols=4)
test_table.style = "Light Grid Accent 1"
test_table.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ["Test File", "Tests", "Focus", "Oracle Types"]
test_data = [
    ("test_invalid_login.py", "5", "Authentication (negative tests)", "State Validation, Expected Value Comparison"),
    ("test_doctor_appointment_booking.py", "3", "Doctor workflow", "State Validation"),
    ("test_lab_test_assignment.py", "4", "Lab technician workflow", "State Validation"),
    ("test_patient_registration.py", "5", "User registration", "State Validation, Expected Value Comparison"),
    ("test_payment_insufficient_balance.py", "4", "Payment UI elements", "State Validation"),
    ("test_api_endpoints.py", "6", "Backend API endpoints", "Expected Value Comparison, Invariant"),
]
for i, (c1, c2, c3, c4) in enumerate([headers] + test_data):
    test_table.rows[i].cells[0].text = c1
    test_table.rows[i].cells[1].text = c2
    test_table.rows[i].cells[2].text = c3
    test_table.rows[i].cells[3].text = c4
doc.add_paragraph("")

# ── Section 4: Test Results ──
doc.add_heading("4. Test Results Summary", level=1)
doc.add_paragraph(
    "All 27 tests were executed on a fresh database. Results: 26 passed, 1 skipped, 0 failed."
)

result_table = doc.add_table(rows=3, cols=3)
result_table.style = "Light Grid Accent 1"
result_table.alignment = WD_TABLE_ALIGNMENT.CENTER
result_table.rows[0].cells[0].text = "Status"
result_table.rows[0].cells[1].text = "Count"
result_table.rows[0].cells[2].text = "Percentage"
result_table.rows[1].cells[0].text = "Passed"
result_table.rows[1].cells[1].text = "26"
result_table.rows[1].cells[2].text = "96.3%"
result_table.rows[2].cells[0].text = "Skipped"
result_table.rows[2].cells[1].text = "1"
result_table.rows[2].cells[2].text = "3.7%"
doc.add_paragraph("")

# ── Section 5: Screenshots ──
doc.add_heading("5. Screenshots", level=1)
doc.add_paragraph("The following screenshots demonstrate key automation scenarios:")

screenshots = [
    ("Login Page", "01_login_page.png"),
    ("Admin Dashboard", "02_admin_dashboard.png"),
    ("Doctor Dashboard", "03_doctor_dashboard.png"),
    ("Patient Dashboard", "04_patient_dashboard.png"),
    ("Lab Dashboard", "05_lab_dashboard.png"),
    ("Lab Pending Tests", "06_lab_pending_tests.png"),
    ("Registration Page", "07_register_page.png"),
    ("Invalid Login Attempt", "08_invalid_login.png"),
    ("HTML Test Report", "09_test_report.png"),
]

for i, (caption, filename) in enumerate(screenshots, 1):
    img_path = os.path.join(SCR_DIR, filename)
    if os.path.exists(img_path):
        doc.add_heading(f"5.{i} {caption}", level=2)
        doc.add_picture(img_path, width=Inches(6.0))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ── Section 6: Coding Guidelines Compliance ──
doc.add_heading("6. Coding Guidelines Compliance", level=1)

guidelines = [
    ("Modular Structure",
     "Tests, utilities, configuration, and test data are organized in separate directories "
     "(tests/, utils/, config/, test_data/)."),
    ("Meaningful Test Names",
     "Tests follow the pattern test_<feature>_<scenario>() — e.g., "
     "test_invalid_login_wrong_password, test_payment_insufficient_balance."),
    ("No Hardcoded Values",
     "All URLs, credentials, timeouts, and expected values are stored in config/settings.py "
     "or test_data/*.json. Tests reference these instead of hardcoding."),
    ("Oracle Documentation",
     "Every test docstring includes: What is being checked, Why it is correct, and Oracle Type."),
    ("Reusable Helpers",
     "Common browser interactions (click_safe, fill_input, get_text, is_present) are encapsulated "
     "in utils/web_utils.py. API and DB helpers are in utils/api_utils.py and utils/db_utils.py."),
]

for title_text, desc in guidelines:
    doc.add_heading(title_text, level=2)
    doc.add_paragraph(desc)

# ── Section 7: Tools Used ──
doc.add_heading("7. Tools & Technologies", level=1)
tools = [
    "Selenium WebDriver — Browser automation (Chrome, headless mode)",
    "Python requests — API endpoint testing",
    "pytest — Test runner with HTML/JUnit reporting",
    "python-docx — Word document generation",
    "SQLite — Database verification (read-only)",
    "ChromeDriver — WebDriver for Google Chrome",
]
for tool in tools:
    doc.add_paragraph(tool, style="List Bullet")

# ── Section 8: Conclusions ──
doc.add_heading("8. Conclusions", level=1)
doc.add_paragraph(
    "Phase 6 automation implementation successfully establishes a robust, maintainable test "
    "framework for the Smart Hospital system. All tests pass on a clean database, covering "
    "authentication, role-based dashboards, registration, payment UI, lab workflows, and API "
    "endpoints. The modular architecture ensures scalability for future test additions."
)

doc.save(DOC_PATH)
print(f"Document saved: {DOC_PATH}")

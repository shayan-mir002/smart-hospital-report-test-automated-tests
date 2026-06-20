"""
settings.py - Centralized Configuration for Phase 6 Automation
==============================================================
Purpose:
    All hardcoded values live here — URLs, credentials, timeouts, paths.
    Tests import from here instead of hardcoding values inline.

Guideline: NEVER hardcode URLs, credentials, or paths in test files.
           Always reference config.settings.* or test_data files.
"""

import os
from pathlib import Path

# ──────────────────────────────────────────────
# Base Paths
# ──────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"
TEST_DATA_DIR = BASE_DIR / "test_data"
SCREENSHOT_DIR = BASE_DIR / "screenshots"

# Auto-create directories if they don't exist
for _dir in [REPORT_DIR, SCREENSHOT_DIR]:
    _dir.mkdir(parents=True, exist_ok=True)

# ──────────────────────────────────────────────
# Application URLs
# ──────────────────────────────────────────────
APP_HOST = os.getenv("SHRMS_HOST", "localhost")
APP_PORT = int(os.getenv("SHRMS_PORT", "5000"))
BASE_URL = f"http://{APP_HOST}:{APP_PORT}"

# Page Routes
ROUTES = {
    "home": "/",
    "login": "/login",
    "register": "/register",
    "logout": "/logout",
    "dashboard": "/dashboard",
    "admin": "/admin",
    "doctor": "/doctor",
    "patient": "/patient",
    "lab": "/lab",
    "lab_pending": "/lab/pending",
    "doctor_respond": "/doctor?respond_to={patient_id}",
}

# ──────────────────────────────────────────────
# Browser / WebDriver Settings
# ──────────────────────────────────────────────
BROWSER = os.getenv("SELENIUM_BROWSER", "chrome")  # chrome / firefox / edge
HEADLESS = os.getenv("SELENIUM_HEADLESS", "true").lower() == "true"
IMPLICIT_WAIT = 5          # seconds (fail fast)
PAGE_LOAD_TIMEOUT = 15     # seconds
EXPLICIT_WAIT = 10         # WebDriverWait default

# Chrome Driver paths
CHROME_DRIVER_PATHS = [
    "C:\\chromedriver.exe",
    "C:\\Program Files\\chromedriver.exe",
    "C:\\Program Files (x86)\\chromedriver.exe",
    "/usr/local/bin/chromedriver",
    "/usr/bin/chromedriver",
]

# ──────────────────────────────────────────────
# Test Timeouts & Retries
# ──────────────────────────────────────────────
API_TIMEOUT = 10
MAX_RETRIES = 3
RETRY_DELAY = 2

# ──────────────────────────────────────────────
# Database (SQLite — shared with Flask app)
# ──────────────────────────────────────────────
DB_PATH = os.getenv(
    "SHRMS_DB_PATH",
    str(Path(BASE_DIR).parent / "instance" / "hospital.db"),
)

# ──────────────────────────────────────────────
# Screenshot Settings
# ──────────────────────────────────────────────
SCREENSHOT_ON_FAILURE = True
SCREENSHOT_FORMAT = "png"

# ──────────────────────────────────────────────
# Reporting
# ──────────────────────────────────────────────
REPORT_FORMAT = "html"   # html / xml / json
REPORT_FILE = REPORT_DIR / "phase6_test_report.html"
JUNIT_REPORT = REPORT_DIR / "phase6_junit_report.xml"

"""
conftest.py - Phase 7 Pytest Configuration
=============================================
Purpose:
    Provides fixtures with logging, clean sessions, and repeatability
    features. Every test gets a fresh browser session.

Phase 7 Requirements:
    - Assertions with traceability
    - Logs for each test
    - Repeatable (clean session per test)
    - Stable (non-flaky via explicit waits)
"""

import pytest
import json
import sqlite3
import logging
from pathlib import Path
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait

from utils.logger import setup_logger, log

# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────
BASE_URL = "http://localhost:5000"
IMPLICIT_WAIT = 5
PAGE_LOAD_TIMEOUT = 15
EXPLICIT_WAIT = 10
HEADLESS = True

CHROME_DRIVER_PATHS = [
    "C:\\chromedriver.exe",
    "C:\\Program Files\\chromedriver.exe",
    "C:\\Program Files (x86)\\chromedriver.exe",
    "/usr/local/bin/chromedriver",
    "/usr/bin/chromedriver",
]

TEST_DATA_DIR = Path(__file__).parent / "test_data"


# ──────────────────────────────────────────────
# Session-scoped fixtures
# ──────────────────────────────────────────────

@pytest.fixture(scope="session")
def logger():
    """Phase 7: Shared logger for all tests."""
    return setup_logger("Phase7")


@pytest.fixture(scope="session")
def test_users():
    """Load test users from JSON."""
    path = TEST_DATA_DIR / "users.json"
    if path.exists():
        with open(path) as f:
            return json.load(f)
    return {
        "valid_users": {
            "admin": {"username": "admin", "password": "password"},
            "doctor": {"username": "doctor", "password": "password"},
            "patient": {"username": "patient", "password": "password"},
            "labtech": {"username": "labtech", "password": "password"},
        },
        "invalid_users": {
            "wrong_password": {"username": "admin", "password": "wrongpass"},
            "nonexistent": {"username": "ghost_999", "password": "x"},
        }
    }


# ──────────────────────────────────────────────
# WebDriver fixture (per-test for repeatability)
# ──────────────────────────────────────────────

def _find_chromedriver():
    for path in CHROME_DRIVER_PATHS:
        if Path(path).exists():
            return path
    return None


@pytest.fixture
def driver(logger):
    """
    Phase 7: Fresh browser per test for repeatability.

    Key stability features:
        - Headless mode (no UI interference)
        - Explicit waits (no time.sleep)
        - Clean session (no shared state)
    """
    logger.info("Initializing Chrome WebDriver (headless)")

    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver_path = _find_chromedriver()
    if driver_path:
        service = Service(driver_path)
        instance = webdriver.Chrome(service=service, options=options)
    else:
        instance = webdriver.Chrome(options=options)

    instance.implicitly_wait(IMPLICIT_WAIT)
    instance.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

    yield instance

    logger.info("Quitting WebDriver")
    instance.quit()


@pytest.fixture
def wait(driver):
    """WebDriverWait with explicit timeout."""
    return WebDriverWait(driver, EXPLICIT_WAIT)


@pytest.fixture
def base_url():
    """Application base URL."""
    return BASE_URL


@pytest.fixture
def clean_session(driver, base_url, logger):
    """
    Phase 7: Clean session per test for repeatability.

    Why: Prevents test interdependence (cookies, session data).
    """
    logger.info("Cleaning browser session")
    driver.delete_all_cookies()
    driver.get(f"{base_url}/login")


# ──────────────────────────────────────────────
# DB fixture for state validation
# ──────────────────────────────────────────────

@pytest.fixture
def db():
    """SQLite connection for database state verification."""
    db_path = Path(__file__).resolve().parent.parent / "instance" / "hospital.db"

    class DBVerifier:
        def __init__(self):
            self.path = str(db_path)

        def _conn(self):
            conn = sqlite3.connect(self.path)
            conn.row_factory = sqlite3.Row
            return conn

        def exists(self, table, where_clause):
            conn = self._conn()
            try:
                cur = conn.execute(f"SELECT COUNT(*) as c FROM {table} WHERE {where_clause}")
                row = cur.fetchone()
                return row["c"] > 0
            finally:
                conn.close()

        def count(self, table, where_clause="1=1"):
            conn = self._conn()
            try:
                cur = conn.execute(f"SELECT COUNT(*) as c FROM {table} WHERE {where_clause}")
                return cur.fetchone()["c"]
            finally:
                conn.close()

    return DBVerifier()


# ──────────────────────────────────────────────
# Phase 7: Custom markers
# ──────────────────────────────────────────────

def pytest_configure(config):
    markers = [
        ("auth", "Authentication tests (login, register, logout)"),
        ("doctor", "Doctor dashboard and workflow tests"),
        ("patient", "Patient dashboard and workflow tests"),
        ("lab", "Lab technician tests"),
        ("admin", "Admin panel tests"),
        ("api", "API endpoint tests"),
        ("positive", "Positive/valid test scenarios"),
        ("negative", "Negative/invalid test scenarios"),
        ("repeatable", "Tests verified as repeatable (non-flaky)"),
    ]
    for name, desc in markers:
        config.addinivalue_line("markers", name)

    # Phase 7: Log test session start
    log.info("=" * 60)
    log.info("PHASE 7: TEST EXECUTION STARTED")
    log.info(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    log.info("=" * 60)

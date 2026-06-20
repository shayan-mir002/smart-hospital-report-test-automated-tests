"""
conftest.py - Pytest Fixtures for Phase 6 Automation
======================================================
Purpose:
    Defines all shared fixtures — browser, API client, DB verifier,
    user credentials, and test data loaders.

Guideline:
    - Fixtures provide configuration, not hardcoded values.
    - Tests declare fixture dependencies explicitly.
"""

import pytest
import json
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait

from config.settings import (
    BASE_URL,
    BROWSER,
    HEADLESS,
    CHROME_DRIVER_PATHS,
    IMPLICIT_WAIT,
    PAGE_LOAD_TIMEOUT,
    EXPLICIT_WAIT,
    TEST_DATA_DIR,
)
from utils.api_utils import APIClient
from utils.db_utils import DBVerifier
from utils.web_utils import BrowserActions


# ──────────────────────────────────────────────
# Data Loader Fixtures
# ──────────────────────────────────────────────

@pytest.fixture(scope="session")
def test_users():
    """Load test user credentials from test_data/users.json."""
    path = TEST_DATA_DIR / "users.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="session")
def test_cases():
    """Load test case definitions from test_data/test_cases.json."""
    path = TEST_DATA_DIR / "test_cases.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ──────────────────────────────────────────────
# WebDriver Fixtures
# ──────────────────────────────────────────────

@pytest.fixture(scope="session")
def chrome_driver_path():
    """Find ChromeDriver on the system."""
    for path in CHROME_DRIVER_PATHS:
        if Path(path).exists():
            return path
    return None


@pytest.fixture
def driver(chrome_driver_path):
    """
    Initialize and return a Selenium WebDriver instance.

    Phase 6 improvements:
        - Headless mode (no browser UI)
        - Reduced timeouts (fail fast)
        - No sandbox / disable GPU for CI compatibility
    """
    options = webdriver.ChromeOptions()

    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--start-maximized")
    options.add_argument("--window-size=1920,1080")

    if chrome_driver_path:
        service = Service(chrome_driver_path)
        instance = webdriver.Chrome(service=service, options=options)
    else:
        instance = webdriver.Chrome(options=options)

    instance.implicitly_wait(IMPLICIT_WAIT)
    instance.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

    yield instance
    instance.quit()


# ──────────────────────────────────────────────
# Utility Fixtures
# ──────────────────────────────────────────────

@pytest.fixture
def base_url():
    """Base URL of the application."""
    return BASE_URL


@pytest.fixture
def wait(driver):
    """WebDriverWait instance."""
    return WebDriverWait(driver, EXPLICIT_WAIT)


@pytest.fixture
def actions(driver, wait):
    """BrowserActions convenience wrapper."""
    return BrowserActions(driver, wait)


@pytest.fixture
def api():
    """API client for backend testing."""
    return APIClient()


@pytest.fixture
def db():
    """Database verifier for state validation."""
    return DBVerifier()


@pytest.fixture
def clean_session(driver, base_url):
    """
    Ensure clean browser session before each test.
    Clears cookies and navigates to login page.
    """
    driver.delete_all_cookies()
    driver.get(f"{base_url}/login")
    yield


# ──────────────────────────────────────────────
# Pytest Hooks
# ──────────────────────────────────────────────

def pytest_configure(config):
    """Register custom markers."""
    config.addinivalue_line("markers", "web: Web UI tests (Selenium)")
    config.addinivalue_line("markers", "api: API tests (requests)")
    config.addinivalue_line("markers", "positive: Positive/valid test scenarios")
    config.addinivalue_line("markers", "negative: Negative/invalid test scenarios")
    config.addinivalue_line("markers", "security: Security-focused tests")

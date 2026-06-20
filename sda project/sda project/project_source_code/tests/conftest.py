"""
conftest.py - Pytest Configuration with Stability Improvements
Phase 6: Automation Implementation

Changes from original:
    1. Added --headless=new mode (fast, no popup windows)
    2. Added --no-sandbox and --disable-dev-shm-usage for stability
    3. Reduced implicit_wait to 5 (faster failure detection)
    4. Reduced page_load_timeout to 15 (faster timeout)
    5. Added --disable-gpu for headless compatibility
    6. Added session cleanup fixture (fresh state per test)
    7. Added rerun support for flaky test detection
"""

import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from datetime import datetime


@pytest.fixture(scope="session")
def chrome_driver_path():
    """Get Chrome driver path - adjust if needed"""
    possible_paths = [
        "C:\\chromedriver.exe",
        "C:\\Program Files\\chromedriver.exe",
        "C:\\Program Files (x86)\\chromedriver.exe",
        "/usr/local/bin/chromedriver",
        "/usr/bin/chromedriver",
    ]

    for path in possible_paths:
        if os.path.exists(path):
            return path

    return None


@pytest.fixture
def driver(chrome_driver_path):
    """
    Initialize and return Chrome WebDriver.
    
    Stability improvements:
        - Headless mode enabled (no browser UI)
        - Reduced timeouts (fail fast)
        - No sandbox for CI compatibility
        - Disabled GPU for headless rendering
    """
    options = webdriver.ChromeOptions()

    # === Phase 6: Stability Improvements ===
    options.add_argument("--headless=new")                 # No browser window
    options.add_argument("--no-sandbox")                   # CI compatibility
    options.add_argument("--disable-dev-shm-usage")         # Shared memory fix
    options.add_argument("--disable-gpu")                   # Headless rendering
    # ======================================

    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--window-size=1920,1080")

    if chrome_driver_path:
        service = Service(chrome_driver_path)
        driver = webdriver.Chrome(service=service, options=options)
    else:
        driver = webdriver.Chrome(options=options)

    # === Phase 6: Faster timeouts ===
    driver.implicitly_wait(5)        # Reduced from 10
    driver.set_page_load_timeout(15) # Reduced from 30

    yield driver

    driver.quit()


@pytest.fixture
def base_url():
    """Base URL of the application"""
    return "http://localhost:5000"


@pytest.fixture
def test_users():
    """Test user credentials"""
    return {
        "admin": {"username": "admin", "password": "password"},
        "doctor": {"username": "doctor", "password": "password"},
        "doctor2": {"username": "dr_smith", "password": "password"},
        "patient": {"username": "patient", "password": "password"},
        "patient2": {"username": "john_doe", "password": "password"},
        "labtech": {"username": "labtech", "password": "password"},
    }


@pytest.fixture
def wait(driver):
    """WebDriverWait instance with 10 second timeout"""
    return WebDriverWait(driver, 10)


@pytest.fixture
def clean_session(driver, base_url):
    """
    Phase 6: Ensure clean session before each test.
    
    This fixture prevents test interdependence by:
        1. Clearing cookies (logging out any previous user)
        2. Navigating to login page (fresh state)
    
    Use: def test_something(self, clean_session, driver, ...):
    """
    import time
    driver.delete_all_cookies()
    for attempt in range(3):
        try:
            driver.get(f"{base_url}/login")
            break
        except Exception:
            if attempt == 2:
                raise
            time.sleep(3)
    yield


def pytest_configure(config):
    """Configure pytest with custom markers"""
    markers = [
        "gui: GUI tests using Selenium WebDriver",
        "auth: Authentication tests (login, register, logout)",
        "navigation: Navigation tests (page navigation, menu, links)",
        "forms: Form submission and validation tests",
        "admin: Admin portal tests",
        "doctor: Doctor portal tests",
        "patient: Patient portal tests",
        "labtech: Lab technician portal tests",
        "flaky: Tests known to be flaky (Phase 8 tracking)",
    ]
    for marker in markers:
        config.addinivalue_line("markers", marker)


def pytest_addoption(parser):
    """Phase 8: Add custom options for flaky test handling"""
    parser.addoption(
        "--flaky-check",
        action="store_true",
        default=False,
        help="Run tests 3 times to identify flaky tests"
    )

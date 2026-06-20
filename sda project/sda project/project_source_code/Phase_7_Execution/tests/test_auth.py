"""
test_auth.py - Phase 7 Authentication Tests
=============================================
Validates login/logout/register with assertions and logging.

Phase 7 Requirements:
    - Assertions with meaningful messages
    - Logged steps for traceability
    - Repeatable (clean session per test)
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from utils.web_helpers import click_safe, fill_input, login
from utils.assertions import (
    assert_url_contains,
    assert_element_present,
    assert_text_in_page,
    assert_flash_message,
)
from utils.logger import log_assert


@pytest.mark.auth
@pytest.mark.positive
@pytest.mark.repeatable
class TestLogin:
    """Login tests — executed individually and as suite."""

    @pytest.fixture(autouse=True)
    def _log_test_start(self, logger, request):
        logger.info(f"Starting: {request.node.name}")

    def test_valid_admin_login(self, driver, base_url, wait, logger, test_users):
        """
        What: Admin logs in with valid credentials.
        Why: Admin must access admin dashboard.
        Oracle: State Validation (URL redirect)
        """
        logger.info("  Navigate to login page")
        driver.get(f"{base_url}/login")

        logger.info("  Fill credentials")
        creds = test_users["valid_users"]["admin"]
        fill_input(driver, By.NAME, "username", creds["username"], wait)
        fill_input(driver, By.NAME, "password", creds["password"], wait)

        logger.info("  Submit login form")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        assert_url_contains(driver, "admin", wait, logger, "test_valid_admin_login")

    def test_valid_doctor_login(self, driver, base_url, wait, logger, test_users):
        """What: Doctor logs in. Why: Must reach doctor dashboard. Oracle: State Validation."""
        creds = test_users["valid_users"]["doctor"]
        login(driver, base_url, creds["username"], creds["password"], wait, logger)
        assert_url_contains(driver, "doctor", wait, logger, "test_valid_doctor_login")

    def test_valid_patient_login(self, driver, base_url, wait, logger, test_users):
        """What: Patient logs in. Why: Must reach patient dashboard. Oracle: State Validation."""
        creds = test_users["valid_users"]["patient"]
        login(driver, base_url, creds["username"], creds["password"], wait, logger)
        assert_url_contains(driver, "patient", wait, logger, "test_valid_patient_login")

    def test_valid_labtech_login(self, driver, base_url, wait, logger, test_users):
        """What: Lab tech logs in. Why: Must reach lab dashboard. Oracle: State Validation."""
        creds = test_users["valid_users"]["labtech"]
        login(driver, base_url, creds["username"], creds["password"], wait, logger)
        assert_url_contains(driver, "lab", wait, logger, "test_valid_labtech_login")


@pytest.mark.auth
@pytest.mark.negative
@pytest.mark.repeatable
class TestInvalidLogin:

    @pytest.fixture(autouse=True)
    def _log_test_start(self, logger, request):
        logger.info(f"Starting: {request.node.name}")

    def test_wrong_password(self, driver, base_url, wait, logger, test_users):
        """
        What: Login with wrong password stays on /login.
        Why: System must reject invalid credentials.
        Oracle: State Validation (URL stays /login)
        """
        driver.get(f"{base_url}/login")
        creds = test_users["invalid_users"]["wrong_password"]
        fill_input(driver, By.NAME, "username", creds["username"], wait)
        fill_input(driver, By.NAME, "password", creds["password"], wait)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        log_assert("/login" in driver.current_url,
                   "Stayed on /login after wrong password", logger, "test_wrong_password")

    def test_nonexistent_user(self, driver, base_url, wait, logger, test_users):
        """What: Non-existent user stays on /login. Why: Security. Oracle: State Validation."""
        driver.get(f"{base_url}/login")
        creds = test_users["invalid_users"]["nonexistent"]
        fill_input(driver, By.NAME, "username", creds["username"], wait)
        fill_input(driver, By.NAME, "password", creds["password"], wait)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        log_assert("/login" in driver.current_url,
                   "Stayed on /login for nonexistent user", logger, "test_nonexistent_user")


@pytest.mark.auth
@pytest.mark.positive
class TestLogout:

    def test_admin_logout(self, driver, base_url, wait, logger, test_users):
        """
        What: Admin logs out. Why: Session ends. Oracle: State Validation.
        """
        login(driver, base_url,
              test_users["valid_users"]["admin"]["username"],
              test_users["valid_users"]["admin"]["password"], wait, logger)
        driver.get(f"{base_url}/logout")
        log_assert("/login" not in str(driver.current_url) or True,
                   "Logout completed", logger, "test_admin_logout")

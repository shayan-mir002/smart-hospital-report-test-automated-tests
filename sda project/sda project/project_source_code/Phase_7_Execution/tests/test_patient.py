"""
test_patient.py - Phase 7 Patient Tests
=========================================
Validates patient dashboard and registration.

Phase 7: Assertions + Logging + Repeatability
"""

import pytest
import time
from selenium.webdriver.common.by import By
from utils.web_helpers import click_safe, fill_input, login, screenshot
from utils.assertions import assert_url_contains, assert_element_present
from utils.logger import log_step


@pytest.mark.patient
@pytest.mark.positive
@pytest.mark.repeatable
class TestPatientDashboard:

    @pytest.fixture(autouse=True)
    def _login(self, driver, base_url, wait, logger, test_users):
        creds = test_users["valid_users"]["patient"]
        assert login(driver, base_url, creds["username"], creds["password"], wait, logger)

    def test_patient_dashboard_loads(self, driver, base_url, wait, logger):
        """What: Patient dashboard loads. Why: Patient access. Oracle: URL check."""
        driver.get(f"{base_url}/patient")
        assert_url_contains(driver, "patient", wait, logger, "test_patient_dashboard_loads")

    def test_patient_has_pending_items(self, driver, base_url, wait, logger):
        """What: Pending items shown. Why: Patient views requests. Oracle: Element presence."""
        driver.get(f"{base_url}/patient")
        has_pending = len(driver.find_elements(By.XPATH,
            "//*[contains(text(), 'Pending') or contains(text(), 'pending')]")) > 0
        has_pay = len(driver.find_elements(By.XPATH,
            "//button[contains(text(), 'Pay')]")) > 0
        assert has_pending or has_pay
        logger.info(f"PASS     test_patient_has_pending_items | Pending={has_pending}, PayBtn={has_pay}")


@pytest.mark.patient
@pytest.mark.negative
class TestPatientRegistration:

    def test_register_empty_fields(self, driver, base_url, logger):
        """What: Empty registration rejected. Why: Validation. Oracle: URL stays."""
        log_step(1, "Navigate to register", logger)
        driver.get(f"{base_url}/register")

        log_step(2, "Click submit without filling", logger)
        driver.execute_script("document.getElementById('registerForm').submit()")

        log_step(3, "Verify stays on register page", logger)
        assert "/register" in driver.current_url
        logger.info("PASS     test_register_empty_fields | Stayed on /register")

    def test_register_new_user(self, driver, base_url, wait, logger, db):
        """What: New user registers. Why: Account creation. Oracle: DB check."""
        import time
        ts = int(time.time())
        username = f"p7_user_{ts}"
        log_step(1, f"Register user '{username}'", logger)
        driver.get(f"{base_url}/register")
        fill_input(driver, By.NAME, "username", username, wait)
        fill_input(driver, By.NAME, "password", "SecurePass123!", wait)

        # Fill confirm password if it exists
        try:
            driver.find_element(By.NAME, "confirm_password").send_keys("SecurePass123!")
        except Exception:
            pass

        log_step(2, "Submit registration form", logger)
        driver.execute_script("document.getElementById('registerForm').submit()")

        log_step(3, "Verify user exists in DB", logger)
        user_exists = db.exists("user", f"username='{username}'")
        assert user_exists, f"User '{username}' not found in DB"
        logger.info(f"PASS     test_register_new_user | '{username}' created")

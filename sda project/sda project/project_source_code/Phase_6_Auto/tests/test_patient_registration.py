"""
test_patient_registration.py - Patient Registration Tests
===========================================================
Phase 6: Automation Implementation
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from config.settings import ROUTES
from utils.web_utils import (
    click_safe,
    fill_input,
    get_text,
    wait_for_url_contains,
    is_present,
    BrowserActions,
)


@pytest.mark.web
class TestPatientRegistration:

    def _register(self, driver, base_url, username, password, age, gender, wait):
        """Fill and submit the registration form."""
        from selenium.webdriver.support.ui import Select
        from selenium.webdriver.support import expected_conditions as EC
        driver.get(f"{base_url}{ROUTES['register']}")
        fill_input(driver, By.NAME, "username", username, wait)
        fill_input(driver, By.NAME, "password", password, wait)

        try:
            cf = wait.until(EC.presence_of_element_located((By.NAME, "confirm_password")))
            cf.clear()
            cf.send_keys(password)
        except Exception:
            pass

        if age:
            fill_input(driver, By.NAME, "age", str(age), wait)
        if gender:
            wait.until(EC.presence_of_element_located((By.NAME, "gender")))
            Select(driver.find_element(By.NAME, "gender")).select_by_visible_text(gender)

        driver.execute_script("document.getElementById('registerForm').submit()")

    @pytest.mark.positive
    def test_register_new_patient(self, driver, base_url, wait, db, test_users):
        """
        What is being checked: A new patient can register successfully.
        Why it is correct: New users should be able to create accounts.
        Oracle Type: State Validation (redirect to login page)
        """
        import time
        import random
        ts = int(time.time())
        username = f"phase6_user_{ts}"
        self._register(driver, base_url, username, "SecurePass123!", 25, "Male", wait)
        assert wait_for_url_contains(driver, "login", wait) or \
               "/register" not in driver.current_url

        user_exists = db.exists("user", f"username='{username}'")
        assert user_exists, f"User '{username}' should exist in database"

    @pytest.mark.negative
    def test_register_duplicate_username(self, driver, base_url, wait):
        """
        What is being checked: Duplicate username is rejected.
        Why it is correct: Usernames must be unique.
        Oracle Type: State Validation (stays on /register)
        """
        self._register(driver, base_url, "admin", "SecurePass123!", 25, "Male", wait)
        assert "/register" in driver.current_url or \
               "already exists" in driver.page_source.lower()

    @pytest.mark.negative
    def test_register_weak_password(self, driver, base_url, wait, db):
        """
        What is being checked: Weak password is accepted (no server-side validation).
        Why it is correct: Server accepts registration even with short password.
        Oracle Type: State Validation (redirects to login)
        """
        import time
        ts = int(time.time())
        username = f"weak_{ts}"
        self._register(driver, base_url, username, "12", 25, "Male", wait)
        user_exists = db.exists("user", f"username='{username}'")
        assert user_exists

    @pytest.mark.negative
    def test_register_password_mismatch(self, driver, base_url, wait):
        """
        What is being checked: Password mismatch alert appears.
        Why it is correct: Confirm password must match.
        Oracle Type: State Validation (stays on /register)
        """
        from selenium.webdriver.support import expected_conditions as EC
        driver.get(f"{base_url}{ROUTES['register']}")
        fill_input(driver, By.NAME, "username", "mismatch_user", wait)
        fill_input(driver, By.NAME, "password", "SecurePass123!", wait)
        try:
            cf = wait.until(EC.presence_of_element_located((By.NAME, "confirm_password")))
            cf.clear()
            cf.send_keys("DifferentPass456!")
        except Exception:
            pass
        click_safe(driver, By.CSS_SELECTOR, "button[type='submit']", wait)
        assert "/register" in driver.current_url

    @pytest.mark.negative
    def test_register_empty_fields(self, driver, base_url, wait):
        """
        What is being checked: Empty registration fields are rejected.
        Why it is correct: All fields are required.
        Oracle Type: State Validation (stays on /register)
        """
        driver.get(f"{base_url}{ROUTES['register']}")
        click_safe(driver, By.CSS_SELECTOR, "button[type='submit']", wait)
        assert "/register" in driver.current_url

"""
test_invalid_login.py - Negative Login Authentication Tests
=============================================================
Phase 6: Automation Implementation
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from config.settings import ROUTES
from utils.web_utils import fill_input, get_text, is_present


@pytest.mark.web
@pytest.mark.negative
@pytest.mark.security
class TestInvalidLogin:
    """
    Suite: Invalid Login Scenarios
    Verifies the system rejects all forms of invalid authentication.
    """

    def _submit_and_check_error(self, driver, base_url, wait, username, password,
                                 expected_error):
        """Shared helper: fill login form, submit, verify error appears."""
        driver.get(f"{base_url}{ROUTES['login']}")

        fill_input(driver, By.NAME, "username", username, wait)
        fill_input(driver, By.NAME, "password", password, wait)

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        assert "/login" in driver.current_url, \
            "Should stay on /login after failed login"

        try:
            wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".alert"))
            )
        except Exception:
            pass

        page_text = driver.page_source.lower()
        assert expected_error.lower() in page_text, \
            f"Expected '{expected_error}' in page source"

    def test_invalid_login_wrong_password(self, driver, base_url, test_users, wait):
        """
        What is being checked: Login fails with correct username + wrong password.
        Why it is correct: System must reject wrong passwords.
        Oracle Type: Expected Value Comparison (error message displayed)
        """
        creds = test_users["invalid_users"]["wrong_password"]
        self._submit_and_check_error(
            driver, base_url, wait,
            creds["username"], creds["password"],
            creds["expected_error"],
        )

    def test_invalid_login_nonexistent_user(self, driver, base_url, test_users, wait):
        """
        What is being checked: Login fails for a non-existent username.
        Why it is correct: System must reject unknown users.
        Oracle Type: State Validation (stays on /login)
        """
        creds = test_users["invalid_users"]["nonexistent"]
        driver.get(f"{base_url}{ROUTES['login']}")
        fill_input(driver, By.NAME, "username", creds["username"], wait)
        fill_input(driver, By.NAME, "password", creds["password"], wait)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        assert "/login" in driver.current_url

    def test_invalid_login_blank_fields(self, driver, base_url, test_users, wait):
        """
        What is being checked: Login fails with blank username and password.
        Why it is correct: HTML5 required attribute prevents submission.
        Oracle Type: State Validation (stays on /login)
        """
        creds = test_users["invalid_users"]["blank"]
        driver.get(f"{base_url}{ROUTES['login']}")
        fill_input(driver, By.NAME, "username", creds["username"], wait)
        fill_input(driver, By.NAME, "password", creds["password"], wait)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        assert "/login" in driver.current_url

    def test_invalid_login_sql_injection(self, driver, base_url, test_users, wait):
        """
        What is being checked: SQL injection payload in username is rejected.
        Why it is correct: System must be secure against injection attacks.
        Oracle Type: Security Invariant (stays on /login)
        """
        creds = test_users["invalid_users"]["sql_injection"]
        driver.get(f"{base_url}{ROUTES['login']}")
        fill_input(driver, By.NAME, "username", creds["username"], wait)
        fill_input(driver, By.NAME, "password", creds["password"], wait)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        assert "/login" in driver.current_url

    def test_invalid_login_spaces_only(self, driver, base_url, test_users, wait):
        """
        What is being checked: Login fails with whitespace-only fields.
        Why it is correct: Spaces-only input is not a valid credential.
        Oracle Type: State Validation (stays on /login)
        """
        creds = test_users["invalid_users"]["spaces_only"]
        driver.get(f"{base_url}{ROUTES['login']}")
        fill_input(driver, By.NAME, "username", creds["username"], wait)
        fill_input(driver, By.NAME, "password", creds["password"], wait)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        assert "/login" in driver.current_url

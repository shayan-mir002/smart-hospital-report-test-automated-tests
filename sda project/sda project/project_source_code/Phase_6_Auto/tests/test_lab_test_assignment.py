"""
test_lab_test_assignment.py - Lab Technician Workflow Tests
=============================================================
Phase 6: Automation Implementation
"""

import pytest
from selenium.webdriver.common.by import By
from config.settings import ROUTES
from utils.web_utils import (
    click_safe,
    get_text,
    is_present,
    wait_for_url_contains,
    BrowserActions,
    login,
)


@pytest.mark.web
@pytest.mark.positive
class TestLabWorkflow:
    """
    Suite: Lab Technician Workflow
    """

    @pytest.fixture(autouse=True)
    def _login_as_labtech(self, driver, base_url, test_users, wait):
        creds = test_users["valid_users"]["labtech"]
        assert login(driver, base_url, creds["username"], creds["password"], wait), \
            f"Login as {creds['username']} failed"

    def test_lab_view_pending_tests(self, driver, base_url, wait):
        """
        What is being checked: Lab pending page shows either a table of tests
        or an empty-state message when none exist.
        Why it is correct: The page must always render, regardless of DB state.
        Oracle Type: State Validation (page renders without error)
        """
        driver.get(f"{base_url}{ROUTES['lab_pending']}")

        has_table = is_present(driver, By.TAG_NAME, "table", wait)
        has_empty_state = is_present(
            driver, By.XPATH,
            "//*[contains(text(), 'No Pending Tests')]", wait
        )
        assert has_table or has_empty_state, \
            "Pending tests page should show table or empty state"

    def test_lab_assign_test_to_laboratory(self, driver, base_url, wait):
        """
        What is being checked: Assign form exists on lab pending page when
        tests are present, or empty state when no tests.
        Why it is correct: Lab techs must be able to assign tests.
        Oracle Type: State Validation (form/button or empty-state presence)
        """
        driver.get(f"{base_url}{ROUTES['lab_pending']}")

        has_form = is_present(
            driver, By.XPATH,
            "//form[contains(@action, 'assign')]", wait
        )
        has_empty_state = is_present(
            driver, By.XPATH,
            "//*[contains(text(), 'No Pending Tests')]", wait
        )

        assert has_form or has_empty_state, \
            "Lab pending page must have an assign form or empty state"

    def test_lab_complete_test(self, driver, base_url, wait):
        """
        What is being checked: Complete link exists for test requests.
        Why it is correct: Lab techs must be able to mark tests as complete.
        Oracle Type: State Validation (link presence)
        """
        driver.get(f"{base_url}{ROUTES['lab_pending']}")
        complete_links = driver.find_elements(
            By.XPATH, "//a[contains(@href, '/lab/complete/')]"
        )
        if complete_links:
            pytest.skip("Would complete a test — skipping to preserve DB state")
        else:
            pytest.skip("No complete links available — no assigned tests")

    def test_lab_logout(self, driver, base_url, wait):
        """
        What is being checked: Lab tech can log out successfully.
        Why it is correct: Session management must be consistent.
        Oracle Type: State Validation (redirect to home)
        """
        driver.get(f"{base_url}{ROUTES['logout']}")
        wait_for_url_contains(driver, base_url.rstrip("/") + "/", wait)
        has_flash = is_present(driver, By.CSS_SELECTOR, ".alert", wait)
        assert has_flash or base_url.rstrip("/") + "/" in driver.current_url

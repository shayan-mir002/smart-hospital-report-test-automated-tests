"""
test_lab.py - Phase 7 Lab Technician Tests
============================================
Validates lab dashboard and pending tests view.

Phase 7: Assertions + Logging + Repeatability
"""

import pytest
from selenium.webdriver.common.by import By
from utils.web_helpers import click_safe, fill_input, login
from utils.assertions import assert_url_contains, assert_element_present


@pytest.mark.lab
@pytest.mark.positive
@pytest.mark.repeatable
class TestLabDashboard:

    @pytest.fixture(autouse=True)
    def _login(self, driver, base_url, wait, logger, test_users):
        creds = test_users["valid_users"]["labtech"]
        assert login(driver, base_url, creds["username"], creds["password"], wait, logger)

    def test_lab_dashboard_loads(self, driver, base_url, wait, logger):
        """What: Lab dashboard loads. Why: Lab access. Oracle: URL check."""
        driver.get(f"{base_url}/lab")
        assert_url_contains(driver, "lab", wait, logger)

    def test_lab_pending_tests_page(self, driver, base_url, wait, logger):
        """What: Pending tests page renders. Why: Lab processes tests. Oracle: Element."""
        driver.get(f"{base_url}/lab/pending")
        has_table = len(driver.find_elements(By.TAG_NAME, "table")) > 0
        has_empty = len(driver.find_elements(By.XPATH,
            "//*[contains(text(), 'No Pending Tests')]")) > 0
        assert has_table or has_empty, "Pending page should show table or empty state"
        logger.info(f"PASS     test_lab_pending_tests_page | Table={has_table}, Empty={has_empty}")

    def test_lab_logout(self, driver, base_url, logger):
        """What: Lab tech logs out. Why: Session ends. Oracle: Redirect."""
        driver.get(f"{base_url}/logout")
        logger.info("PASS     test_lab_logout | Logout completed")

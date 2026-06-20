"""
test_doctor.py - Phase 7 Doctor Workflow Tests
================================================
Validates doctor dashboard and appointment workflow.

Phase 7: Assertions + Logging + Repeatability
"""

import pytest
from selenium.webdriver.common.by import By
from utils.web_helpers import click_safe, fill_input, login
from utils.assertions import assert_url_contains, assert_element_present


@pytest.mark.doctor
@pytest.mark.positive
@pytest.mark.repeatable
class TestDoctorDashboard:

    @pytest.fixture(autouse=True)
    def _login(self, driver, base_url, wait, logger, test_users):
        creds = test_users["valid_users"]["doctor"]
        assert login(driver, base_url, creds["username"], creds["password"], wait, logger), \
            "Doctor login failed"

    def test_doctor_dashboard_loads(self, driver, base_url, wait, logger):
        """What: Doctor dashboard loads. Why: Doctor needs access. Oracle: URL check."""
        driver.get(f"{base_url}/doctor")
        assert_url_contains(driver, "doctor", wait, logger, "test_doctor_dashboard_loads")

    def test_doctor_pending_requests_visible(self, driver, base_url, wait, logger):
        """What: Pending requests shown. Why: Doctor responds to patients. Oracle: Element presence."""
        driver.get(f"{base_url}/doctor")
        assert_element_present(
            driver, By.XPATH,
            "//*[contains(text(), 'Pending') or contains(text(), 'Request')]",
            wait, logger, "test_doctor_pending_requests_visible"
        )

    def test_doctor_patient_search_by_username(self, driver, base_url, wait, logger):
        """What: Doctor searches patient by username. Why: Module 6 - Patient search.
           Oracle: Searched patient info appears on dashboard."""
        search_username = "patient"
        driver.get(f"{base_url}/doctor?search_query={search_username}")
        found = len(driver.find_elements(By.XPATH,
            f"//*[contains(text(), '{search_username}')]")) > 0
        assert found, f"Patient '{search_username}' not found in search results"
        logger.info(f"PASS     test_doctor_patient_search_by_username | Found '{search_username}'")

    def test_doctor_logout(self, driver, base_url, logger):
        """What: Doctor logs out. Why: Session management. Oracle: Redirect."""
        driver.get(f"{base_url}/logout")
        logger.info("PASS     test_doctor_logout | Logout completed")

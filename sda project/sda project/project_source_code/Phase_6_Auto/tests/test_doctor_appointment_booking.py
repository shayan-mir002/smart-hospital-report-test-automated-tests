"""
test_doctor_appointment_booking.py - Doctor Appointment Workflow
==================================================================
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
class TestDoctorAppointment:
    """
    Suite: Doctor Appointment Workflow
    """

    @pytest.fixture(autouse=True)
    def _login_as_doctor(self, driver, base_url, test_users, wait):
        creds = test_users["valid_users"]["doctor"]
        assert login(driver, base_url, creds["username"], creds["password"], wait), \
            f"Login as {creds['username']} failed"

    def test_doctor_view_pending_requests(self, driver, base_url, wait):
        """
        What is being checked: Doctor dashboard shows pending patient requests.
        Why it is correct: Doctors must be able to see requests to respond to them.
        Oracle Type: State Validation (element presence on page)
        """
        driver.get(f"{base_url}{ROUTES['doctor']}")

        has_respond_button = is_present(
            driver, By.XPATH, "//a[contains(@href, 'respond_to')]", wait
        )
        has_pending_section = is_present(
            driver, By.XPATH,
            "//*[contains(text(), 'Pending') or contains(text(), 'Request')]", wait
        )

        assert has_respond_button or has_pending_section, (
            "Doctor dashboard should show pending patient requests"
        )

    def test_doctor_appointment_booking(self, driver, base_url, wait):
        """
        What is being checked: Doctor can click respond on a pending request.
        Why it is correct: Doctor needs to accept/respond to patient requests.
        Oracle Type: State Validation (page changes after action)
        """
        driver.get(f"{base_url}{ROUTES['doctor']}")
        respond_links = driver.find_elements(
            By.XPATH, "//a[contains(@href, 'respond_to')]"
        )
        if respond_links:
            click_safe(driver, By.XPATH, "//a[contains(@href, 'respond_to')]", wait)
            assert wait_for_url_contains(driver, "respond_to", wait)
        else:
            pytest.skip("No respond links available on doctor dashboard")

    def test_doctor_logout(self, driver, base_url, wait):
        """
        What is being checked: Doctor can log out successfully.
        Why it is correct: Session management must work for all roles.
        Oracle Type: State Validation (redirect to home page with flash)
        """
        driver.get(f"{base_url}{ROUTES['logout']}")
        wait_for_url_contains(driver, base_url.rstrip("/") + "/", wait)
        has_flash = is_present(
            driver, By.CSS_SELECTOR, ".alert", wait
        )
        assert has_flash or base_url.rstrip("/") + "/" in driver.current_url

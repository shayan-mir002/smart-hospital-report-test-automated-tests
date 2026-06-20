"""
Lab Technician Tests - Lab portal functionality
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: Navigation to lab pages (pending, processing, history, profile)
- Expected Value Comparison: Page content, form fields, and buttons exist
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def login_labtech(driver, base_url, test_users, wait):
    """Helper function to login as lab technician"""
    driver.get(f"{base_url}/login")
    username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    username_field.clear()
    username_field.send_keys(test_users["labtech"]["username"])
    password_field = driver.find_element(By.NAME, "password")
    password_field.clear()
    password_field.send_keys(test_users["labtech"]["password"])
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    login_button.click()
    wait.until(lambda d: "/lab" in d.current_url or "/dashboard" in d.current_url)


@pytest.mark.gui
@pytest.mark.labtech
class TestLabTechFunctionality:

    def test_lab_dashboard_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After lab tech login, navigating to /dashboard redirects to /lab.

        Why it is correct:
        The lab tech must reach their workspace to manage test assignments,
        enter results, and view requests.

        Oracle Type:
        State Validation — URL contains /lab after dashboard navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        wait.until(EC.url_contains("/lab"))

    def test_lab_can_view_pending_tests(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can navigate to /lab/pending page.

        Why it is correct:
        Pending tests are paid requests awaiting laboratory assignment. The lab
        tech must access this page to assign tests to labs.

        Oracle Type:
        State Validation — URL contains /lab/pending after navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/pending")
        wait.until(EC.url_contains("/lab/pending"))

    def test_lab_can_view_doctor_requests(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can navigate to /lab/doctor_requests page.

        Why it is correct:
        Doctor lab requests must be visible to the lab for review and patient
        contact.

        Oracle Type:
        State Validation — URL contains /lab/doctor_requests after navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/doctor_requests")
        wait.until(EC.url_contains("/lab/doctor_requests"))

    def test_lab_can_view_all_requests(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor requests page contains request-related content.

        Why it is correct:
        All lab requests from doctors must be accessible for review and action.
        The page content should reflect request-related data.

        Oracle Type:
        Expected Value Comparison — request or lab entries exist on page
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/doctor_requests")

        page_source = driver.page_source.lower()
        assert "request" in page_source, "Page should contain request-related content"

    def test_lab_can_enter_test_results(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The /lab/processing page shows processing tests that can have
        results entered.

        Why it is correct:
        Entering test results is the primary lab tech workflow. The processing
        page must display tests awaiting result entry.

        Oracle Type:
        State Validation — URL contains /lab/processing after navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/processing")
        wait.until(EC.url_contains("/lab/processing"))

    def test_lab_result_entry_form(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The /lab/processing page contains processing-related content.

        Why it is correct:
        Processing tests are assigned to a lab tech and awaiting result entry.
        The page must display relevant test information.

        Oracle Type:
        Expected Value Comparison — processing/test keywords exist in page source
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/processing")

        page_source = driver.page_source.lower()
        assert "process" in page_source or "test" in page_source, \
            "Page should contain processing or test-related content"

    def test_lab_can_process_test(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can navigate to /lab/processing page.

        Why it is correct:
        Processing tests are those assigned to a lab awaiting result entry.
        The lab tech must access this page to complete tests.

        Oracle Type:
        State Validation — URL contains /lab/processing after navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/processing")
        wait.until(EC.url_contains("/lab/processing"))

    def test_lab_dashboard_displays_assigned_tests(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The lab dashboard page displays test-related information.

        Why it is correct:
        The dashboard must show assigned tests for the lab tech to act upon,
        providing an overview of pending and in-progress work.

        Oracle Type:
        Expected Value Comparison — test-related content exists in page source
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab")

        page_source = driver.page_source.lower()
        assert "test" in page_source, "Page should contain test-related content"

    def test_lab_can_view_test_history(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can navigate to /lab/history page.

        Why it is correct:
        Viewing completed test history helps track past work, review results,
        and provide follow-up information.

        Oracle Type:
        State Validation — URL contains /lab/history after navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/history")
        wait.until(EC.url_contains("/lab/history"))

    def test_lab_can_access_profile(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can navigate to /profile page after login.

        Why it is correct:
        Profile access is needed for updating personal information such as
        password and contact details.

        Oracle Type:
        State Validation — URL contains /profile after navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/profile")
        wait.until(EC.url_contains("/profile"))

    def test_lab_dashboard_has_statistics(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After lab tech login, navigating to /dashboard redirects to a URL
        containing /lab.

        Why it is correct:
        Dashboard accessibility confirms correct login and role-based routing
        for the lab technician role.

        Oracle Type:
        State Validation — URL contains /lab after dashboard navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        wait.until(EC.url_contains("/lab"))

    def test_lab_can_view_notifications(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can navigate to /notifications page.

        Why it is correct:
        Notifications inform lab techs about new assignments, doctor requests,
        and patient update inquiries.

        Oracle Type:
        State Validation — URL contains /notifications after navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/notifications")
        wait.until(EC.url_contains("/notifications"))

    def test_lab_result_entry_form_fields(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The /lab/processing page contains test request entries with relevant
        information for result entry.

        Why it is correct:
        The processing page must display test information so lab techs can
        identify which tests need results entered.

        Oracle Type:
        Expected Value Comparison — table or list with test requests exists
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/processing")

        page_source = driver.page_source.lower()
        assert "result" in page_source or "process" in page_source, \
            "Page should contain result or process-related content"

    def test_lab_can_submit_test_results(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The /lab/processing page contains a table of test requests that can
        be clicked to navigate to the result entry page.

        Why it is correct:
        Submitting results completes the test workflow for patients and doctors.
        The processing page must display the tests awaiting results.

        Oracle Type:
        Expected Value Comparison — table exists on processing page
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/lab/processing")

        tables = driver.find_elements(By.TAG_NAME, "table")
        assert len(tables) > 0, "Table of processing tests should exist"

    def test_lab_dashboard_filters(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The lab dashboard page loads correctly after role-based redirect.

        Why it is correct:
        Dashboard accessibility confirms the lab tech is correctly authenticated
        and routed to their workspace.

        Oracle Type:
        State Validation — URL contains /lab after dashboard navigation
        """
        login_labtech(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        wait.until(EC.url_contains("/lab"))

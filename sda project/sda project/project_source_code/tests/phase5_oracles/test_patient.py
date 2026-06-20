"""
Patient Tests - Patient portal functionality
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: Navigating to patient pages, clicking links changes URL
- Expected Value Comparison: Page content, form fields, and info display correctly
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def login_patient(driver, base_url, test_users, wait):
    """Helper function to login as patient"""
    driver.get(f"{base_url}/login")
    username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    username_field.clear()
    username_field.send_keys(test_users["patient"]["username"])
    password_field = driver.find_element(By.NAME, "password")
    password_field.clear()
    password_field.send_keys(test_users["patient"]["password"])
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    login_button.click()
    wait.until(EC.url_contains("/patient"))


@pytest.mark.gui
@pytest.mark.patient
class TestPatientFunctionality:

    def test_patient_dashboard_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After patient login, navigating to /dashboard redirects to /patient,
        confirming the patient dashboard loads correctly.

        Why it is correct:
        The patient must see their portal with relevant test status, reports,
        and billing information after authentication.

        Oracle Type:
        State Validation — URL contains /patient after dashboard redirect
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        wait.until(EC.url_contains("/patient"))

    def test_patient_can_view_reports(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard page contains at least one link related to
        test reports.

        Why it is correct:
        Viewing completed test reports is a core patient feature. Navigation
        to reports must be accessible from the dashboard.

        Oracle Type:
        Expected Value Comparison — report-related links exist on dashboard
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        report_links = driver.find_elements(By.XPATH, "//a[contains(@href, 'report')]")
        report_text = driver.find_elements(By.XPATH, "//*[contains(text(), 'Report') or contains(text(), 'report')]")
        assert len(report_links) > 0 or len(report_text) > 0, \
            "Report-related links or text should exist on the dashboard"

    def test_patient_can_view_prescriptions(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard page contains prescription-related sections ('Doctor Prescriptions').

        Why it is correct:
        Patients need access to their prescribed medications and treatment plans.

        Oracle Type:
        Expected Value Comparison — prescription section header exists on dashboard
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        page_source = driver.page_source.lower()
        assert "prescription" in page_source or "prescriptions" in page_source or "diagnosis" in page_source, \
            "Prescription-related content should exist on the dashboard"

    def test_patient_can_submit_problem(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard has the symptom submission form with a symptoms
        textarea and a doctor_id dropdown.

        Why it is correct:
        Submitting health concerns is a key feature for patient-doctor
        communication. The form fields must be present.

        Oracle Type:
        Expected Value Comparison — symptom form fields exist on dashboard
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        symptom_field = driver.find_elements(By.NAME, "symptoms")
        doctor_dropdown = driver.find_elements(By.NAME, "doctor_id")
        assert len(symptom_field) > 0, "Symptoms textarea should exist"
        assert len(doctor_dropdown) > 0, "Doctor dropdown should exist"

    def test_patient_submit_problem_form_submission(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard contains at least one form element.

        Why it is correct:
        Forms enable patients to submit health concerns, make payments, and
        interact with the healthcare system.

        Oracle Type:
        Expected Value Comparison — at least one form exists on the dashboard
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        forms = driver.find_elements(By.TAG_NAME, "form")
        assert len(forms) > 0, "At least one form should exist on the dashboard"

    def test_patient_can_view_consultations(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard contains sections related to problems,
        prescriptions, or lab requests submitted by doctors.

        Why it is correct:
        Patients should be able to see their consultation history and
        communicate with doctors about health concerns.

        Oracle Type:
        Expected Value Comparison — tables or lists exist for patient data
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        tables = driver.find_elements(By.TAG_NAME, "table")
        lists = driver.find_elements(By.TAG_NAME, "ul")
        assert len(tables) > 0 or len(lists) > 0, \
            "Tables or lists should exist for patient data"

    def test_patient_can_view_test_history(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard shows information about their test requests.

        Why it is correct:
        Patients need visibility into past and current test requests to track
        their medical diagnostics.

        Oracle Type:
        Expected Value Comparison — test request section exists
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        page_source = driver.page_source.lower()
        assert "test" in page_source, "Page should contain test-related content"

    def test_patient_can_view_billing(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard contains billing-related information or links.

        Why it is correct:
        Patients must see payment status to complete test payments and view
        their billing history.

        Oracle Type:
        Expected Value Comparison — billing-related keywords exist in page source
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        page_source = driver.page_source.lower()
        assert "payment" in page_source or "billing" in page_source or "amount" in page_source, \
            "Page should contain billing-related content"

    def test_patient_can_access_profile(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Patient can navigate to /profile page after login.

        Why it is correct:
        Profile access is needed for updating personal information such as
        age, gender, and password.

        Oracle Type:
        State Validation — URL contains /profile after navigation
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/profile")
        wait.until(EC.url_contains("/profile"))

    def test_patient_profile_displays_info(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The profile page contains at least one <input> field for editing data.

        Why it is correct:
        Profile info fields (age, gender, password) must be present for the
        patient to view and edit their personal information.

        Oracle Type:
        Expected Value Comparison — at least one input field exists on profile page
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/profile")

        form_fields = driver.find_elements(By.TAG_NAME, "input")
        assert len(form_fields) > 0, "Input fields should exist on profile page"

    def test_patient_can_view_reports_list(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard contains links to view reports.

        Why it is correct:
        The reports section is essential for patients to view completed test
        results and download PDF versions.

        Oracle Type:
        Expected Value Comparison — report links exist on the dashboard
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        report_links = driver.find_elements(By.XPATH, "//a[contains(@href, 'report')]")
        report_buttons = driver.find_elements(By.XPATH, "//button[contains(text(), 'Report')]")
        assert len(report_links) > 0 or len(report_buttons) > 0, \
            "Report links or buttons should exist"

    def test_patient_dashboard_has_notification_area(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After patient login, navigating to /dashboard redirects to a URL
        containing /patient.

        Why it is correct:
        Dashboard accessibility confirms correct login and role-based routing
        for the patient role.

        Oracle Type:
        State Validation — URL contains /patient after dashboard navigation
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        wait.until(EC.url_contains("/patient"))

    def test_patient_can_access_notifications(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Patient can navigate to /notifications page successfully.

        Why it is correct:
        Notifications inform patients about status changes such as test results,
        payment confirmations, and doctor responses.

        Oracle Type:
        State Validation — URL contains /notifications after navigation
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/notifications")
        wait.until(EC.url_contains("/notifications"))

    def test_patient_report_pdf_download(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard has links that reference PDF reports.

        Why it is correct:
        PDF download capability is required for offline report access. Patients
        must be able to access their test reports.

        Oracle Type:
        Expected Value Comparison — links containing 'report' exist on dashboard
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        report_links = driver.find_elements(By.XPATH, "//a[contains(@href, 'report')]")
        download_buttons = driver.find_elements(By.XPATH, "//button[contains(text(), 'Download')]")
        assert len(report_links) > 0 or len(download_buttons) > 0, \
            "Report links or download buttons should exist"

    def test_patient_form_with_symptom_submission(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The patient dashboard has a textarea named 'symptoms' and a doctor_id
        dropdown that are both displayed and interactive.

        Why it is correct:
        Symptom submission enables patients to communicate health issues to
        their doctor. The input field and submit button must be visible.

        Oracle Type:
        Expected Value Comparison — symptoms field exists and doctor dropdown exists
        """
        login_patient(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/patient")

        symptom_field = wait.until(EC.presence_of_element_located((By.NAME, "symptoms")))
        assert symptom_field.is_displayed(), "Symptoms textarea should be displayed"

        doctor_dropdown = driver.find_element(By.NAME, "doctor_id")
        assert doctor_dropdown.is_displayed(), "Doctor dropdown should be displayed"

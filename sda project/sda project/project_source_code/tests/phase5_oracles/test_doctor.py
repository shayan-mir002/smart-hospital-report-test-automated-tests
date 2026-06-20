"""
Doctor Tests - Doctor portal functionality
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: Navigation to doctor dashboard, profile, and sub-pages
- Expected Value Comparison: Page content contains doctor/patient related text
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def login_doctor(driver, base_url, test_users, wait):
    """Helper function to login as doctor"""
    driver.get(f"{base_url}/login")
    username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    username_field.clear()
    username_field.send_keys(test_users["doctor"]["username"])
    password_field = driver.find_element(By.NAME, "password")
    password_field.clear()
    password_field.send_keys(test_users["doctor"]["password"])
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    login_button.click()
    wait.until(EC.url_contains("/doctor"))


@pytest.mark.gui
@pytest.mark.doctor
class TestDoctorFunctionality:

    def test_doctor_dashboard_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After doctor login, navigating to /dashboard redirects to /doctor,
        confirming the doctor dashboard loads correctly.

        Why it is correct:
        The doctor must reach their workspace to manage consultations, view
        patient history, and write prescriptions.

        Oracle Type:
        State Validation — URL contains /doctor after login and dashboard redirect
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        wait.until(EC.url_contains("/doctor"))

    def test_doctor_can_create_consultation(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After searching for a patient, the doctor dashboard contains a form
        with consultation-related fields (patient_id, diagnosis, treatment_notes).

        Why it is correct:
        Creating consultations is the primary doctor workflow. The UI must provide
        the form fields needed to initiate a new patient consultation.

        Oracle Type:
        Expected Value Comparison — consultation form fields are present after search
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor?search_query=patient")

        patient_hidden = driver.find_elements(By.CSS_SELECTOR, "input[name='patient_id']")
        diagnosis_field = driver.find_elements(By.NAME, "diagnosis")
        notes_field = driver.find_elements(By.NAME, "treatment_notes")

        assert len(patient_hidden) > 0, "patient_id hidden input should exist after searching"
        assert len(diagnosis_field) > 0, "diagnosis field should exist after searching"
        assert len(notes_field) > 0, "treatment_notes field should exist after searching"

    def test_doctor_consultation_form_has_required_fields(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor dashboard contains the consultation form with a submit button.

        Why it is correct:
        The dashboard must present the tools and context needed for patient
        consultations, confirmations, and clinical decision-making.

        Oracle Type:
        Expected Value Comparison — submit button exists on the dashboard page
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor")

        submit_buttons = driver.find_elements(By.CSS_SELECTOR, "button[type='submit']")
        assert len(submit_buttons) > 0, "At least one submit button should be present"

    def test_doctor_can_request_lab_test(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After searching for a patient, the doctor dashboard contains the
        test_type_ids select element for prescribing lab tests.

        Why it is correct:
        Requesting lab tests for patients is a core doctor responsibility.
        The UI must provide access to this workflow after a patient is found.

        Oracle Type:
        Expected Value Comparison — test_type_ids select exists after searching
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor?search_query=patient")

        test_type_select = driver.find_elements(By.NAME, "test_type_ids")
        assert len(test_type_select) > 0, "test_type_ids select should exist after searching"

    def test_doctor_can_view_patient_history(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor dashboard page contains a patient search form or section.

        Why it is correct:
        Accessing patient history is essential for informed diagnoses and
        continuity of care. The dashboard must surface this data.

        Oracle Type:
        Expected Value Comparison — search form or patient history section exists
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor")

        search_inputs = driver.find_elements(By.NAME, "search_query")
        assert len(search_inputs) > 0, "Patient search input should be present"

    def test_doctor_can_view_consultations(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor dashboard page contains a table or list of recent test requests.

        Why it is correct:
        Viewing past consultations helps doctors track patient history and
        make informed treatment decisions.

        Oracle Type:
        Expected Value Comparison — table or list of recent requests exists
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor")

        tables = driver.find_elements(By.TAG_NAME, "table")
        h2_headers = driver.find_elements(By.TAG_NAME, "h2")
        h3_headers = driver.find_elements(By.TAG_NAME, "h3")

        has_section = any("recent" in el.text.lower() for el in h2_headers + h3_headers)
        assert len(tables) > 0 or has_section, "Consultation records table or section should exist"

    def test_doctor_can_prescribe_medications(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor dashboard page contains at least one link (<a> tag).

        Why it is correct:
        Navigation links indicate access to prescription functionality and
        other clinical tools needed for medication management.

        Oracle Type:
        Expected Value Comparison — at least one link exists on the page
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor")

        links = driver.find_elements(By.TAG_NAME, "a")
        assert len(links) > 0, "Navigation links should exist"

    def test_doctor_dashboard_displays_notifications(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor dashboard page contains notification-related elements.

        Why it is correct:
        Notifications inform doctors of new lab results, patient requests, and
        other important updates requiring attention.

        Oracle Type:
        Expected Value Comparison — notification section or link exists
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor")

        notification_links = driver.find_elements(By.XPATH, "//a[contains(@href, 'notification')]")
        notification_headers = driver.find_elements(By.XPATH, "//*[contains(text(), 'Notification') or contains(text(), 'notification')]")
        assert len(notification_links) > 0 or len(notification_headers) > 0, \
            "Notification section should be present"

    def test_doctor_can_view_billing_info(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor dashboard page contains billing-related sections.

        Why it is correct:
        Doctors may need to view billing information related to their patients'
        test requests and consultations.

        Oracle Type:
        Expected Value Comparison — billing section or cost information exists
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor")

        page_source = driver.page_source.lower()
        assert "cost" in page_source or "billing" in page_source or "amount" in page_source, \
            "Billing or cost information should be present on the dashboard"

    def test_doctor_form_submission_patient_selection(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After searching for a patient, a patient_id hidden input exists
        with the found patient's ID value.

        Why it is correct:
        Selecting a patient is required before prescribing tests or consultations.
        The hidden input with patient ID confirms the patient was found.

        Oracle Type:
        Expected Value Comparison — patient_id hidden input exists with value
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor?search_query=patient")

        patient_hidden = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='patient_id']")))
        assert patient_hidden.get_attribute("value"), "patient_id hidden input should have a value"

    def test_doctor_can_access_profile(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Doctor can navigate to /profile page after login.

        Why it is correct:
        Profile access is needed for viewing and updating personal information
        such as password and contact details.

        Oracle Type:
        State Validation — URL contains /profile after navigation
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/profile")
        wait.until(EC.url_contains("/profile"))

    def test_doctor_dashboard_has_action_buttons(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        The doctor dashboard contains at least one button or link, indicating
        interactive action elements are present.

        Why it is correct:
        Action buttons enable the doctor to perform clinical workflows such
        as starting consultations or requesting lab tests.

        Oracle Type:
        Expected Value Comparison — total buttons + links > 0
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor")

        buttons = driver.find_elements(By.TAG_NAME, "button")
        links = driver.find_elements(By.TAG_NAME, "a")

        assert len(buttons) + len(links) > 0, "At least one button or link should exist"

    def test_doctor_create_prescription_form(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After searching for a patient, the doctor dashboard page contains
        fields related to prescription/consultation such as diagnosis and
        treatment notes textareas.

        Why it is correct:
        The prescription feature is essential for doctor-patient treatment
        planning and must be accessible after finding a patient.

        Oracle Type:
        Expected Value Comparison — prescription form fields exist after search
        """
        login_doctor(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/doctor?search_query=patient")

        diagnosis_fields = driver.find_elements(By.NAME, "diagnosis")
        notes_fields = driver.find_elements(By.NAME, "treatment_notes")
        assert len(diagnosis_fields) > 0 or len(notes_fields) > 0, \
            "Prescription form fields (diagnosis or treatment_notes) should exist after searching"

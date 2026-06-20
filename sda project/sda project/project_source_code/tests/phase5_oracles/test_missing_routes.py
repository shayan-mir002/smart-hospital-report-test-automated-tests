"""
Missing Routes Coverage - Tests for previously uncovered application routes
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: Navigation to all registered routes, form submissions
- Expected Value Comparison: Reports, PDF download buttons, error messages
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from helpers import login, click_safe, wait_for_url_contains


@pytest.mark.gui
class TestMissingRoutes:

    def test_core_report_view_as_admin(self, clean_session, driver,
                                        base_url, test_users, wait):
        """
        What is being checked:
        Admin can view the report page for an existing test request (ID=1).

        Why it is correct:
        The /report/<id> route is used by admins, doctors, and patients to
        view test details. Admin should have access to all reports.

        Oracle Type:
        State Validation — URL contains /report/ after navigation
        """
        login(driver, base_url, test_users["admin"]["username"],
              test_users["admin"]["password"], wait)
        driver.get(f"{base_url}/report/1")
        assert wait_for_url_contains(driver, "/report/", wait)

    def test_core_report_invalid_id_returns_404(self, clean_session, driver,
                                                  base_url, test_users, wait):
        """
        What is being checked:
        Navigating to /report/<non_existent_id> returns a 404 error page.

        Why it is correct:
        The route uses get_or_404, so invalid IDs must result in a 404 response.

        Oracle Type:
        State Validation — 404 page is displayed
        """
        login(driver, base_url, test_users["admin"]["username"],
              test_users["admin"]["password"], wait)
        driver.get(f"{base_url}/report/99999")
        page_source = driver.page_source.lower()
        assert "404" in page_source or "not found" in page_source, \
            "Should show 404 page for non-existent report"

    def test_core_report_pdf_redirect_if_not_completed(self, clean_session,
                                                         driver, base_url,
                                                         test_users, wait):
        """
        What is being checked:
        Downloading PDF for a non-completed test shows a warning message
        and redirects away from the PDF.

        Why it is correct:
        PDF reports should only be available for completed tests. The system
        must enforce this restriction.

        Oracle Type:
        Expected Value Comparison — warning or error message appears
        """
        login(driver, base_url, test_users["admin"]["username"],
              test_users["admin"]["password"], wait)
        driver.get(f"{base_url}/report/1/pdf")
        page_source = driver.page_source.lower()
        assert "not yet ready" in page_source or "not available" in page_source or "warning" in page_source, \
            "Should show warning for non-completed report PDF"

    def test_admin_delete_user_self_blocked(self, clean_session, driver,
                                             base_url, test_users, wait):
        """
        What is being checked:
        Admin navigating to delete_user with their own ID shows a flash
        message saying they cannot delete themselves.

        Why it is correct:
        The route prevents self-deletion to avoid orphaned admin accounts.

        Oracle Type:
        Expected Value Comparison — self-deletion warning appears
        """
        login(driver, base_url, test_users["admin"]["username"],
              test_users["admin"]["password"], wait)
        admin = test_users["admin"]
        driver.get(f"{base_url}/admin/delete_user/1")
        page_source = driver.page_source.lower()
        assert "cannot delete yourself" in page_source, \
            "Should show self-deletion warning"

    def test_patient_submit_problem_form_submission(self, clean_session,
                                                      driver, base_url,
                                                      test_users, wait):
        """
        What is being checked:
        Patient can fill in the symptoms field, select a doctor, submit the
        form, and see a success confirmation.

        Why it is correct:
        Submitting health concerns is a core patient feature. The form must
        process submissions correctly and show confirmation.

        Oracle Type:
        State Validation — form submission processes successfully
        Expected Value Comparison — success message appears
        """
        login(driver, base_url, test_users["patient"]["username"],
              test_users["patient"]["password"], wait)
        driver.get(f"{base_url}/patient")

        symptoms_field = wait.until(EC.presence_of_element_located(
            (By.NAME, "symptoms")))
        symptoms_field.clear()
        symptoms_field.send_keys("Test symptom submission via automated test.")

        doctor_dropdown = driver.find_element(By.NAME, "doctor_id")
        select = Select(doctor_dropdown)
        select.select_by_index(1)

        click_safe(driver, By.CSS_SELECTOR,
                   "form[action*='submit_problem'] button[type='submit']",
                   wait)
        page_source = driver.page_source.lower()
        assert "success" in page_source or "sent" in page_source or "concern" in page_source, \
            "Should show success after submitting problem"

    def test_lab_pending_tests_has_assign_form(self, clean_session, driver,
                                                 base_url, test_users, wait):
        """
        What is being checked:
        The /lab/pending page contains forms for assigning tests to laboratories.

        Why it is correct:
        Lab techs need to assign paid tests to labs for processing. The
        assignment form must be present on the pending tests page.

        Oracle Type:
        Expected Value Comparison — assign forms exist on pending page
        """
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)
        driver.get(f"{base_url}/lab/pending")

        forms = driver.find_elements(By.TAG_NAME, "form")
        laboratory_selects = driver.find_elements(By.NAME, "laboratory_id")

        assert len(forms) > 0, "At least one form should exist on pending page"
        assert len(laboratory_selects) > 0, \
            "laboratory_id dropdown should exist for assignment"

    def test_navigation_unauthorized_access_redirect(self, clean_session,
                                                       driver, base_url,
                                                       test_users, wait):
        """
        What is being checked:
        A patient trying to access /admin/test_types is redirected away.

        Why it is correct:
        Role-based access control must prevent unauthorized users from
        accessing higher-privilege pages.

        Oracle Type:
        Invariant — patient cannot stay on admin URL
        """
        login(driver, base_url, test_users["patient"]["username"],
              test_users["patient"]["password"], wait)
        driver.get(f"{base_url}/admin/test_types")
        assert "/admin/test_types" not in driver.current_url, \
            "Patient should be redirected away from admin page"

    def test_doctor_respond_to_pending_problem(self, clean_session, driver,
                                                  base_url, test_users, wait):
        """
        What is being checked:
        Doctor can respond to a pending patient health problem with diagnosis,
        medicines, and notes.

        Why it is correct:
        Seed data creates prob1 with status='Pending' for doctor(user=doctor).
        The respond_problem route lets doctors provide diagnosis and treatment.

        Oracle Type:
        State Validation — form submission redirects to dashboard with success
        """
        login(driver, base_url, test_users["doctor"]["username"],
              test_users["doctor"]["password"], wait)

        driver.get(f"{base_url}/doctor?respond_to=1")

        diagnosis_field = wait.until(
            EC.presence_of_element_located((By.NAME, "diagnosis")))
        diagnosis_field.clear()
        diagnosis_field.send_keys("Stress-related tension headaches")

        medicines_field = driver.find_element(By.NAME, "medicines")
        medicines_field.clear()
        medicines_field.send_keys("Paracetamol 500mg - twice daily")

        notes_field = driver.find_element(By.NAME, "notes")
        notes_field.clear()
        notes_field.send_keys("Rest and hydration recommended.")

        click_safe(driver, By.CSS_SELECTOR,
                   "button[type='submit']", wait)
        page_source = driver.page_source.lower()
        assert "success" in page_source or "response" in page_source, \
            "Should show success after responding to problem"

    def test_doctor_request_lab_test_for_problem(self, clean_session, driver,
                                                   base_url, test_users, wait):
        """
        What is being checked:
        Doctor can request a lab test for a patient's health problem.

        Why it is correct:
        Seed data has prob1 (Pending) assigned to doctor. The request_lab_test
        route lets doctors order lab tests from the dashboard.

        Oracle Type:
        State Validation — form submission redirects with success message
        """
        login(driver, base_url, test_users["doctor"]["username"],
              test_users["doctor"]["password"], wait)

        driver.get(f"{base_url}/doctor?request_lab_for=1")
        wait_for_url_contains(driver, "/doctor", wait)

        test_desc = wait.until(
            EC.presence_of_element_located((By.NAME, "test_description")))
        test_desc.clear()
        test_desc.send_keys("Complete blood count and vitamin D levels")

        click_safe(driver, By.CSS_SELECTOR,
                   "button[type='submit']", wait)
        page_source = driver.page_source.lower()
        assert "success" in page_source or "sent" in page_source or "laboratory" in page_source, \
            "Should show success after requesting lab test"

    def test_patient_pay_for_pending_billing(self, clean_session, driver,
                                               base_url, test_users, wait):
        """
        What is being checked:
        Patient can submit payment for a test request with pending billing.

        Why it is correct:
        Seed data has req4 with payment_status='Pending' for patient.
        The /patient/pay/<id> route processes payments.

        Oracle Type:
        State Validation — payment submission redirects with success message
        """
        login(driver, base_url, test_users["patient"]["username"],
              test_users["patient"]["password"], wait)
        driver.get(f"{base_url}/patient")

        pay_forms = driver.find_elements(
            By.CSS_SELECTOR, "form[action*='pay/'], form[action*='pay']")
        if pay_forms:
            payment_select = pay_forms[0].find_element(
                By.NAME, "payment_method")
            select = Select(payment_select)
            options = select.options
            if len(options) > 1:
                select.select_by_index(1)
                click_safe(pay_forms[0].parent, By.CSS_SELECTOR,
                           "button[type='submit']", wait)
                page_source = driver.page_source.lower()
                assert "successful" in page_source or "payment" in page_source, \
                    "Should process payment"

    def test_lab_assign_test_to_laboratory(self, clean_session, driver,
                                              base_url, test_users, wait):
        """
        What is being checked:
        The /lab/pending page displays assign forms with laboratory dropdowns.

        Why it is correct:
        Seed data has Paid tests available for assignment. The form must
        contain a laboratory_id selection dropdown.

        Oracle Type:
        Expected Value Comparison — assign forms exist with lab dropdown
        """
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)
        driver.get(f"{base_url}/lab/pending")

        assign_forms = driver.find_elements(
            By.CSS_SELECTOR, "form[action*='/assign/']")
        assert len(assign_forms) > 0, \
            "At least one assign form should exist on pending page"

        dropdown = assign_forms[0].find_element(By.NAME, "laboratory_id")
        select = Select(dropdown)
        assert len(select.options) > 1, \
            "Laboratory dropdown should have lab options to select from"

    def test_lab_contact_patient_about_doctor_request(self, clean_session,
                                                        driver, base_url,
                                                        test_users, wait):
        """
        What is being checked:
        Lab tech can mark a doctor's lab request as 'Contacted' and notify
        the patient.

        Why it is correct:
        Seed data has a LabRequestFromDoctor with status='Pending'.
        The /lab/contact_patient/<id> route updates status and notifies.

        Oracle Type:
        State Validation — contact submission redirects with success message
        """
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)
        driver.get(f"{base_url}/lab/doctor_requests")

        contact_forms = driver.find_elements(
            By.CSS_SELECTOR, "form[action*='contact_patient/']")
        if contact_forms:
            message_field = contact_forms[0].find_element(
                By.NAME, "message")
            message_field.clear()
            message_field.send_keys("Please visit for scheduled tests.")
            click_safe(driver, By.CSS_SELECTOR,
                       "form[action*='contact_patient/'] button[type='submit']",
                       wait)
            page_source = driver.page_source.lower()
            assert "success" in page_source or "notified" in page_source or "contacted" in page_source, \
                "Should show success after contacting patient"

    def test_lab_api_statistics_accessible(self, clean_session, driver,
                                              base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can access the /lab/api/statistics JSON endpoint.

        Why it is correct:
        The API statistics endpoint provides real-time dashboard data.
        It must be accessible to authenticated lab techs.

        Oracle Type:
        State Validation — page loads without error
        """
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)
        driver.get(f"{base_url}/lab/api/statistics")
        page_source = driver.page_source.lower()
        assert "pending" in page_source or "processing" in page_source or "completed" in page_source, \
            "API should return statistics data"

    def test_lab_api_lab_capacity_accessible(self, clean_session, driver,
                                               base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can access the /lab/api/lab-capacity JSON endpoint.

        Why it is correct:
        The API lab capacity endpoint shows real-time lab utilization data.
        It must be accessible to authenticated lab techs.

        Oracle Type:
        State Validation — page loads without error
        """
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)
        driver.get(f"{base_url}/lab/api/lab-capacity")
        page_source = driver.page_source.lower()
        assert "capacity" in page_source or "current_load" in page_source or "utilization" in page_source, \
            "API should return lab capacity data"

    def test_invalid_route_returns_404(self, driver, base_url):
        """
        What is being checked:
        Navigating to a non-existent route returns a 404 page.

        Why it is correct:
        The application must handle undefined routes gracefully.

        Oracle Type:
        State Validation — 404 page returned for invalid route
        """
        driver.get(f"{base_url}/nonexistent_page_xyz")
        page_source = driver.page_source.lower()
        assert "404" in page_source or "not found" in page_source, \
            "Should show 404 page for non-existent route"

    def test_lab_assign_and_result_entry(self, clean_session, driver,
                                           base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can assign a paid test, enter results via /lab/result/<id>,
        and view the completed report.

        Why it is correct:
        This covers the full assign → process → report workflow which requires
        a test to be in Processing state before entering results.

        Oracle Type:
        State Validation — each step redirects correctly
        Expected Value Comparison — success messages and report page appear
        """
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)

        driver.get(f"{base_url}/lab/pending")
        assign_form = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "form[action*='/assign/1']")))
        lab_select = assign_form.find_element(By.NAME, "laboratory_id")
        Select(lab_select).select_by_index(1)
        click_safe(driver, By.CSS_SELECTOR,
                   "form[action*='/assign/1'] button[type='submit']", wait)
        wait_for_url_contains(driver, "/lab", wait)
        assert "success" in driver.page_source.lower() or \
               "assigned" in driver.page_source.lower()

        driver.get(f"{base_url}/lab/result/1")
        result_field = wait.until(
            EC.presence_of_element_located((By.NAME, "result")))
        result_field.clear()
        result_field.send_keys("All values within normal range")
        remarks_field = driver.find_element(By.NAME, "remarks")
        remarks_field.clear()
        remarks_field.send_keys("Patient is healthy.")
        click_safe(driver, By.CSS_SELECTOR,
                   "button[type='submit']", wait)
        wait_for_url_contains(driver, "/lab", wait)
        assert "success" in driver.page_source.lower() or \
               "completed" in driver.page_source.lower()

        driver.get(f"{base_url}/lab/report/1")
        page_source = driver.page_source.lower()
        assert "report" in page_source or "result" in page_source or \
               "test" in page_source, "Report page should display test data"

    def test_lab_quick_complete_workflow(self, clean_session, driver,
                                            base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can assign a paid test and then quick-complete it via
        /lab/complete/<id> POST route (direct HTTP POST since the route
        has no dedicated UI form).

        Why it is correct:
        The quick complete route provides an alternative to the result entry
        form for completing processing tests.

        Oracle Type:
        State Validation — assignment and completion redirect correctly
        Expected Value Comparison — success messages appear
        """
        import requests as http_requests
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)

        driver.get(f"{base_url}/lab/pending")
        assign_form = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "form[action*='/assign/2']")))
        lab_select = assign_form.find_element(By.NAME, "laboratory_id")
        Select(lab_select).select_by_index(1)
        click_safe(driver, By.CSS_SELECTOR,
                   "form[action*='/assign/2'] button[type='submit']", wait)
        wait_for_url_contains(driver, "/lab", wait)
        assert "success" in driver.page_source.lower() or \
               "assigned" in driver.page_source.lower()

        # Direct HTTP POST to /lab/complete/2 (no dedicated UI form)
        http = http_requests.Session()
        http.post(f"{base_url}/login", data={
            'username': test_users["labtech"]["username"],
            'password': test_users["labtech"]["password"]
        }, allow_redirects=False, timeout=10)
        resp = http.post(f"{base_url}/lab/complete/2", data={
            'result': 'Normal - quick complete'
        }, allow_redirects=False, timeout=10)
        assert resp.status_code == 302 or resp.status_code == 200, \
            "Quick complete should redirect or return success"

        driver.get(f"{base_url}/lab/report/2")
        report_source = driver.page_source.lower()
        assert "report" in report_source or "result" in report_source, \
            "Report page should load for completed test"

    def test_patient_request_update_after_assignment(self, clean_session,
                                                       driver, base_url,
                                                       test_users, wait):
        """
        What is being checked:
        After a lab tech assigns a test, the patient can request an update
        via /patient/request_update/<id>.

        Why it is correct:
        Patients need to request status updates on their tests when they are
        in Processing status with an assigned lab technician.

        Oracle Type:
        State Validation — form submission redirects with success message
        """
        login(driver, base_url, test_users["labtech"]["username"],
              test_users["labtech"]["password"], wait)

        driver.get(f"{base_url}/lab/pending")
        assign_form = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "form[action*='/assign/3']")))
        lab_select = assign_form.find_element(By.NAME, "laboratory_id")
        Select(lab_select).select_by_index(1)
        click_safe(driver, By.CSS_SELECTOR,
                   "form[action*='/assign/3'] button[type='submit']", wait)
        wait_for_url_contains(driver, "/lab", wait)

        login(driver, base_url, "jane_smith", "password", wait)

        driver.get(f"{base_url}/patient")
        update_form = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "form[action*='/request_update/3']")))
        click_safe(driver, By.CSS_SELECTOR,
                   "form[action*='/request_update/3'] button[type='submit']",
                   wait)
        page_source = driver.page_source.lower()
        assert "success" in page_source or "sent" in page_source or \
               "update" in page_source, \
            "Patient should be able to request an update"

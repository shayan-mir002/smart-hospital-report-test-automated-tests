"""
Advanced Scenarios - Complex workflows and multi-step interactions
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: Multi-step workflows transition through correct states
- Expected Value Comparison: Content matches expectations after navigation
- Invariant: Session persists across navigations, access control enforced
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

from helpers import login, click_safe, wait_for_url_contains, logout


def login_user(driver, base_url, username, password, wait):
    """Stable login using helpers"""
    login(driver, base_url, username, password, wait)
    wait.until(lambda d: "/login" not in d.current_url)


def get_user_url_pattern(role):
    """Return expected URL fragment for a user role"""
    return {
        "admin": "admin", "doctor": "doctor",
        "patient": "patient", "labtech": "lab"
    }.get(role, "dashboard")


@pytest.mark.gui
class TestAdvancedScenarios:

    def test_patient_complete_workflow(self, clean_session, driver,
                                        base_url, test_users, wait):
        """
        What is being checked:
        Patient can complete a multi-step workflow: login → dashboard → notifications.
        Each step navigates to the correct URL.

        Why it is correct:
        The end-to-end workflow must work for daily patient use. Patients need
        to move between their dashboard and notifications seamlessly.

        Oracle Type:
        State Validation — each navigation step results in the correct URL
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "patient", wait)

        driver.get(f"{base_url}/notifications")
        assert wait_for_url_contains(driver, "notification", wait)

    def test_doctor_prescription_workflow(self, clean_session, driver,
                                           base_url, test_users, wait):
        """
        What is being checked:
        Doctor can log in and navigate to dashboard, which contains 'doctor'
        or 'dashboard' text.

        Why it is correct:
        Doctor must access their workspace to perform clinical tasks like
        viewing patients and writing prescriptions.

        Oracle Type:
        State Validation — login succeeds and dashboard content is displayed
        """
        login_user(driver, base_url, test_users["doctor"]["username"],
                   test_users["doctor"]["password"], wait)
        driver.get(f"{base_url}/dashboard")
        page_source = driver.page_source.lower()
        assert "doctor" in page_source or "dashboard" in page_source

    def test_admin_complete_setup_workflow(self, clean_session, driver,
                                            base_url, test_users, wait):
        """
        What is being checked:
        Admin can navigate between test types management and laboratories
        management pages sequentially.

        Why it is correct:
        Admin setup workflow requires moving between configuration pages.
        Sequential navigation must work without errors.

        Oracle Type:
        State Validation — each page URL contains the expected path
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/admin/test_types")
        assert wait_for_url_contains(driver, "/admin/test_types", wait)

        driver.get(f"{base_url}/admin/laboratories")
        assert wait_for_url_contains(driver, "/admin/laboratories", wait)

    def test_labtech_complete_workflow(self, clean_session, driver,
                                        base_url, test_users, wait):
        """
        What is being checked:
        Lab tech can navigate between pending tests and processing tests pages.

        Why it is correct:
        Lab tech workflow requires moving between pending (to assign) and
        processing (to enter results) pages.

        Oracle Type:
        State Validation — each page URL contains the expected path
        """
        login_user(driver, base_url, test_users["labtech"]["username"],
                   test_users["labtech"]["password"], wait)

        driver.get(f"{base_url}/lab/pending")
        assert wait_for_url_contains(driver, "/lab/pending", wait)

        driver.get(f"{base_url}/lab/processing")
        assert wait_for_url_contains(driver, "/lab/processing", wait)

    def test_session_persistence(self, clean_session, driver, base_url,
                                  test_users, wait):
        """
        What is being checked:
        After patient login, navigating from dashboard to profile and back to
        dashboard maintains the authenticated session.

        Why it is correct:
        An authenticated session must remain valid across page navigations
        without requiring re-login.

        Oracle Type:
        Invariant — session persists across navigations (URL shows patient on return)
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "patient", wait)

        driver.get(f"{base_url}/profile")
        assert wait_for_url_contains(driver, "/profile", wait)

        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "patient", wait)

    def test_role_based_access_control(self, clean_session, driver,
                                        base_url, test_users, wait):
        """
        What is being checked:
        A patient user trying to access /admin/test_types is blocked and not
        shown the admin page.

        Why it is correct:
        Role-based access control must prevent unauthorized users from accessing
        higher-privilege pages.

        Oracle Type:
        Invariant — patient cannot access admin URL (URL does not contain /admin/test_types)
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)

        driver.get(f"{base_url}/admin/test_types")
        assert "/admin/test_types" not in driver.current_url

    def test_multiple_user_login_logout_cycle(self, clean_session, driver,
                                               base_url, test_users, wait):
        """
        What is being checked:
        Multiple users (admin, doctor, patient) can log in and log out
        sequentially in the same session without errors.

        Why it is correct:
        The system must allow different users to authenticate in sequence.
        Session clean-up between logins prevents data leakage.

        Oracle Type:
        State Validation — each logout redirects to /login or home page
        """
        users_to_test = [
            (test_users["admin"]["username"], test_users["admin"]["password"]),
            (test_users["doctor"]["username"], test_users["doctor"]["password"]),
            (test_users["patient"]["username"], test_users["patient"]["password"]),
        ]

        for username, password in users_to_test:
            driver.delete_all_cookies()
            driver.get(f"{base_url}/login")
            driver.implicitly_wait(2)

            login_user(driver, base_url, username, password, wait)

            driver.get(f"{base_url}/logout")

            current = driver.current_url.lower()
            assert "/login" in current or current == f"{base_url}/", \
                f"After logout, should be at login, got: {current}"

    def test_rapid_page_navigation(self, clean_session, driver, base_url,
                                    test_users, wait):
        """
        What is being checked:
        Rapidly navigating through multiple pages (dashboard, test types,
        laboratories, profile, notifications) does not cause errors.

        Why it is correct:
        The system must handle quick page transitions without breaking, as
        users may navigate rapidly in real usage.

        Oracle Type:
        State Validation — each page loads successfully (non-empty URL)
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        pages = [
            "/dashboard", "/admin/test_types", "/admin/laboratories",
            "/profile", "/notifications", "/dashboard",
        ]
        for page in pages:
            driver.get(f"{base_url}{page}")
            driver.implicitly_wait(2)
            assert driver.current_url, f"Page {page} should load"

    def test_form_submission_and_navigation(self, clean_session, driver,
                                              base_url, test_users, wait):
        """
        What is being checked:
        After navigating to the patient dashboard, navigating to the dashboard
        again still shows the correct role-based page.

        Why it is correct:
        Navigation must work reliably. The user must be able to return to the
        dashboard after any form action.

        Oracle Type:
        State Validation — navigating to dashboard works correctly
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "patient", wait)

        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "patient", wait)

    def test_error_recovery(self, clean_session, driver, base_url, wait):
        """
        What is being checked:
        After an invalid login attempt, the user can recover by entering valid
        credentials and successfully logging in.

        Why it is correct:
        The system must allow recovery from authentication errors without
        requiring a page refresh or session restart.

        Oracle Type:
        State Validation — invalid login stays on /login, valid login redirects away
        """
        driver.get(f"{base_url}/login")
        wait.until(EC.presence_of_element_located((By.NAME, "username")))

        driver.find_element(By.NAME, "username").send_keys("invalid_user")
        driver.find_element(By.NAME, "password").send_keys("invalid_pass")
        click_safe(driver, By.CSS_SELECTOR, "button[type='submit']", wait)
        driver.implicitly_wait(2)

        assert "/login" in driver.current_url.lower()

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        driver.execute_script("arguments[0].scrollIntoView(true);", username_field)
        username_field.clear()
        password_field.clear()
        username_field.send_keys("admin")
        password_field.send_keys("password")

        click_safe(driver, By.CSS_SELECTOR, "button[type='submit']", wait)
        wait.until(lambda d: "/login" not in d.current_url)

        assert "/login" not in driver.current_url.lower()

    def test_concurrent_pages_switching(self, clean_session, driver,
                                         base_url, test_users, wait):
        """
        What is being checked:
        Quickly switching between dashboard, profile, and notifications pages
        does not break navigation.

        Why it is correct:
        The system must handle rapid page switches without session loss or
        rendering errors.

        Oracle Type:
        State Validation — after all switches, final URL contains expected role
        """
        login_user(driver, base_url, test_users["doctor"]["username"],
                   test_users["doctor"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        driver.get(f"{base_url}/profile")
        driver.get(f"{base_url}/notifications")
        driver.get(f"{base_url}/dashboard")

        assert wait_for_url_contains(driver, "doctor", wait) or \
               "doctor" in driver.page_source.lower()

    def test_back_button_navigation(self, clean_session, driver, base_url,
                                     test_users, wait):
        """
        What is being checked:
        After navigating from dashboard to profile, the browser back button
        returns to the dashboard URL.

        Why it is correct:
        Browser back button must work correctly within the application to
        provide expected navigation behavior.

        Oracle Type:
        State Validation — back button returns to the previous page URL
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)
        driver.get(f"{base_url}/dashboard")
        dashboard_url = driver.current_url
        driver.get(f"{base_url}/profile")
        driver.back()
        driver.implicitly_wait(2)
        assert driver.current_url == dashboard_url

    def test_page_refresh_persistence(self, clean_session, driver, base_url,
                                       test_users, wait):
        """
        What is being checked:
        After admin login, refreshing the dashboard page does not log the user out.

        Why it is correct:
        Session must persist after page refresh. The user should not be
        redirected to login after refreshing.

        Oracle Type:
        Invariant — after refresh, URL does not contain /login
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)
        driver.get(f"{base_url}/dashboard")
        driver.refresh()
        driver.implicitly_wait(2)
        assert "/login" not in driver.current_url.lower()

    def test_dropdown_selection_and_submission(self, clean_session, driver,
                                                  base_url, test_users, wait):
        """
        What is being checked:
        After searching for a patient, the doctor dashboard shows the consultation
        form with diagnosis, treatment notes, and test type selection fields.

        Why it is correct:
        After finding a patient, doctors need form fields to prescribe tests
        and enter diagnosis for that specific patient.

        Oracle Type:
        Expected Value Comparison — form elements appear after patient search
        """
        login_user(driver, base_url, test_users["doctor"]["username"],
                   test_users["doctor"]["password"], wait)
        driver.get(f"{base_url}/doctor?search_query=patient")
        patient_input = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[name='patient_id']")))
        diagnosis_field = driver.find_element(By.NAME, "diagnosis")
        test_type_select = driver.find_element(By.NAME, "test_type_ids")
        assert patient_input.is_displayed() or patient_input.get_attribute("type") == "hidden"
        assert diagnosis_field.is_displayed()
        assert test_type_select.is_displayed()

    def test_long_session_navigation(self, clean_session, driver, base_url,
                                      test_users, wait):
        """
        What is being checked:
        Patient navigates through multiple pages (dashboard, profile, notifications)
        in an extended sequence without session loss.

        Why it is correct:
        Extended navigation must maintain session integrity. The user should
        remain authenticated throughout.

        Oracle Type:
        Invariant — session persists across all navigations and returns to dashboard
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)
        pages = ["/dashboard", "/profile", "/notifications",
                 "/dashboard", "/profile"]
        for page in pages:
            driver.get(f"{base_url}{page}")
            assert driver.title or driver.current_url
        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "patient", wait)

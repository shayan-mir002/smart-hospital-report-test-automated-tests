"""
Authentication Tests - Login, Registration, Logout
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: Login/logout transitions between pages
- Expected Value Comparison: Form elements exist and display correctly
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time


@pytest.mark.gui
@pytest.mark.auth
class TestAuthentication:

    def test_login_page_loads(self, driver, base_url):
        """
        What is being checked:
        Login page renders with username field, password field, and submit button all visible.

        Why it is correct:
        The login page is the primary authentication gateway. All three elements
        must be present and displayed for the user to enter credentials and submit.

        Oracle Type:
        Expected Value Comparison — each element's is_displayed() must be True
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        assert username_field.is_displayed() is True
        assert password_field.is_displayed() is True
        assert login_button.is_displayed() is True

    def test_valid_admin_login(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Submitting valid admin credentials redirects from /login to /admin dashboard.

        Why it is correct:
        Successful authentication must route users to their role-specific workspace.
        Admin must reach the admin panel to manage users, test types, and labs.

        Oracle Type:
        State Validation — URL transitions from /login to /admin/
        """
        driver.get(f"{base_url}/login")
        assert "/login" in driver.current_url

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(test_users["admin"]["username"])

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(test_users["admin"]["password"])

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

        wait.until(EC.url_contains("/admin"))
        time.sleep(1)
        assert "/admin" in driver.current_url

    def test_valid_doctor_login(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Submitting valid doctor credentials redirects from /login to /doctor dashboard.

        Why it is correct:
        Each role must reach its own dashboard to access role-appropriate features.
        Doctors need their workspace for consultations and prescriptions.

        Oracle Type:
        State Validation — URL transitions from /login to /doctor
        """
        driver.get(f"{base_url}/login")
        assert "/login" in driver.current_url

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(test_users["doctor"]["username"])

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(test_users["doctor"]["password"])

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

        wait.until(EC.url_contains("/doctor"))
        time.sleep(1)
        assert "/doctor" in driver.current_url

    def test_valid_patient_login(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Submitting valid patient credentials redirects from /login to /patient dashboard.

        Why it is correct:
        Patient must reach their portal to view test reports, make payments,
        and submit health concerns to their doctor.

        Oracle Type:
        State Validation — URL transitions from /login to /patient
        """
        driver.get(f"{base_url}/login")
        assert "/login" in driver.current_url

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(test_users["patient"]["username"])

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(test_users["patient"]["password"])

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

        wait.until(EC.url_contains("/patient"))
        time.sleep(1)
        assert "/patient" in driver.current_url

    def test_valid_labtech_login(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Submitting valid lab tech credentials redirects from /login to /lab dashboard.

        Why it is correct:
        Lab tech must reach their workspace to manage test assignments,
        enter results, and view doctor requests.

        Oracle Type:
        State Validation — URL transitions from /login to /lab/ or /dashboard
        """
        driver.get(f"{base_url}/login")
        assert "/login" in driver.current_url

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(test_users["labtech"]["username"])

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(test_users["labtech"]["password"])

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

        wait.until(lambda d: "/lab" in d.current_url or "/dashboard" in d.current_url)
        time.sleep(1)
        assert "/lab" in driver.current_url or "/dashboard" in driver.current_url

    def test_invalid_login_empty_fields(self, driver, base_url):
        """
        What is being checked:
        Submitting the login form with empty username and password keeps the user
        on the /login page rather than granting access.

        Why it is correct:
        Without credentials, authentication must not proceed. The system must
        reject incomplete submissions to enforce security.

        Oracle Type:
        State Validation — URL must remain /login after empty submission
        """
        driver.get(f"{base_url}/login")
        assert "/login" in driver.current_url

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

        time.sleep(1)
        assert "/login" in driver.current_url

    def test_invalid_login_wrong_password(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Login with a valid username but wrong password stays on /login page
        and displays an error message containing 'invalid' or 'error'.

        Why it is correct:
        Invalid credentials must not grant access. The user must be notified
        of the authentication failure while staying on the login page.

        Oracle Type:
        State Validation — URL remains /login, error text present in page source
        """
        driver.get(f"{base_url}/login")
        assert "/login" in driver.current_url

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(test_users["admin"]["username"])

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys("wrongpassword123")

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

        time.sleep(2)
        assert "/login" in driver.current_url
        page_source = driver.page_source.lower()
        assert "invalid" in page_source or "error" in page_source

    def test_invalid_login_nonexistent_user(self, driver, base_url, wait):
        """
        What is being checked:
        Login with a username that does not exist in the database keeps the user
        on the /login page.

        Why it is correct:
        Unknown usernames must be rejected to prevent enumeration attacks and
        unauthorized access attempts.

        Oracle Type:
        State Validation — URL must remain /login after non-existent user submission
        """
        driver.get(f"{base_url}/login")
        assert "/login" in driver.current_url

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys("nonexistentuser12345")

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys("somepassword")

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()

        time.sleep(2)
        assert "/login" in driver.current_url

    def test_logout(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After a valid admin login, navigating to /logout redirects the user
        to the login page.

        Why it is correct:
        Logging out must terminate the authenticated session. Protected pages
        must no longer be accessible without re-authentication.

        Oracle Type:
        State Validation — URL transitions from /admin to /login after logout
        """
        driver.get(f"{base_url}/login")
        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(test_users["admin"]["username"])

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(test_users["admin"]["password"])

        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()
        wait.until(EC.url_contains("/admin"))
        assert "/admin" in driver.current_url

        driver.get(f"{base_url}/logout")

        wait.until(lambda d: "/login" in d.current_url or d.current_url == f"{base_url}/")
        assert "/login" in driver.current_url or driver.current_url == f"{base_url}/"

    def test_register_page_loads(self, driver, base_url):
        """
        What is being checked:
        Registration page renders with username, password, age, gender fields
        and a submit button, all visible.

        Why it is correct:
        New patients require all these fields to create an account. Each element
        must be displayed for the form to be usable.

        Oracle Type:
        Expected Value Comparison — each field's is_displayed() must be True
        """
        driver.get(f"{base_url}/register")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        age_field = driver.find_element(By.NAME, "age")
        gender_field = driver.find_element(By.NAME, "gender")
        register_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        assert username_field.is_displayed() is True
        assert password_field.is_displayed() is True
        assert age_field.is_displayed() is True
        assert gender_field.is_displayed() is True
        assert register_button.is_displayed() is True

    def test_register_new_patient(self, driver, base_url, wait):
        """
        What is being checked:
        Submitting a valid registration form with unique username redirects to
        the /login page and shows a success or registration message.

        Why it is correct:
        After successful registration, the user must be directed to the login page
        so they can authenticate with their new credentials.

        Oracle Type:
        State Validation — URL transitions from /register to /login,
        Expected Value Comparison — success text in page source
        """
        import time as time_module
        unique_username = f"test_patient_{int(time_module.time())}"

        driver.get(f"{base_url}/register")
        assert "/register" in driver.current_url

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(unique_username)

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys("TestPassword123")

        age_field = driver.find_element(By.NAME, "age")
        age_field.clear()
        age_field.send_keys("30")

        from selenium.webdriver.support.ui import Select
        gender_select = Select(driver.find_element(By.NAME, "gender"))
        gender_select.select_by_value("Male")

        driver.execute_script("document.querySelector('form').submit()")

        wait.until(lambda d: "/register" not in d.current_url)

        assert "/login" in driver.current_url.lower()
        page_source = driver.page_source.lower()
        assert "success" in page_source or "registration" in page_source

    def test_register_duplicate_username(self, driver, base_url, test_users):
        """
        What is being checked:
        Submitting a registration form with an existing username results in
        a warning message containing 'exists', 'already', or 'warning'.

        Why it is correct:
        Duplicate usernames must be rejected to maintain unique user identity
        and prevent account confusion.

        Oracle Type:
        Expected Value Comparison — error/warning text appears in page source
        """
        driver.get(f"{base_url}/register")

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys(test_users["patient"]["username"])

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys("SomePassword123")

        confirm_password = driver.find_element(By.ID, "confirm_password")
        confirm_password.send_keys("SomePassword123")

        age_field = driver.find_element(By.NAME, "age")
        age_field.clear()
        age_field.send_keys("25")

        gender_dropdown = driver.find_element(By.NAME, "gender")
        gender_dropdown.click()
        time.sleep(0.5)
        female_option = driver.find_element(By.CSS_SELECTOR, "option[value='Female']")
        female_option.click()

        driver.execute_script("document.querySelector('form').submit()")

        time.sleep(2)
        page_source = driver.page_source.lower()
        assert "exists" in page_source or "already" in page_source or "warning" in page_source

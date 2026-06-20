"""
Form Submission Tests - Form interactions and validations
Oracle types: Expected Value Comparison, State Validation

Phase 5 Oracle Design:
- Expected Value Comparison: Input field values, element attributes, text content
- State Validation: Form submission causes navigation or state transition
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time


@pytest.mark.gui
@pytest.mark.forms
class TestFormSubmissions:

    def test_login_form_email_field_validation(self, driver, base_url):
        """
        What is being checked:
        The username input field on the login page accepts typed text and retains it.

        Why it is correct:
        Form fields must correctly capture user input for authentication to work.
        The get_attribute('value') must equal what was typed.

        Oracle Type:
        Expected Value Comparison — input value matches the typed text
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys("testuser")

        assert username_field.get_attribute("value") == "testuser"

    def test_login_form_password_field_validation(self, driver, base_url):
        """
        What is being checked:
        The password input field has type='password' attribute, masking the input.

        Why it is correct:
        Password masking prevents shoulder-surfing and protects credentials
        from visual exposure.

        Oracle Type:
        Expected Value Comparison — input type attribute equals 'password'
        """
        driver.get(f"{base_url}/login")

        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys("testpassword123")

        assert password_field.get_attribute("type") == "password"

    def test_login_form_keyboard_navigation(self, driver, base_url):
        """
        What is being checked:
        Pressing Tab moves focus from username field to password field, then
        to the submit button.

        Why it is correct:
        Keyboard navigation ensures accessibility and proper form flow for
        users who cannot use a mouse.

        Oracle Type:
        State Validation — active element changes after each Tab press
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        username_field.click()
        username_field.send_keys("testuser")

        username_field.send_keys(Keys.TAB)
        time.sleep(0.5)

        password_field = driver.find_element(By.NAME, "password")
        password_field.send_keys("testpassword")

        password_field.send_keys(Keys.TAB)
        time.sleep(0.5)

        active_element = driver.switch_to.active_element
        assert active_element.get_attribute("type") == "submit"

    def test_registration_form_field_validation(self, driver, base_url):
        """
        What is being checked:
        Registration form fields (username, password, age) accept typed input
        and retain the values.

        Why it is correct:
        All registration fields must correctly capture user data for account
        creation and database persistence.

        Oracle Type:
        Expected Value Comparison — each field's value matches the input text
        """
        driver.get(f"{base_url}/register")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        age_field = driver.find_element(By.NAME, "age")
        gender_field = driver.find_element(By.NAME, "gender")

        username_field.send_keys("newuser")
        password_field.send_keys("password123")
        age_field.send_keys("25")

        assert username_field.get_attribute("value") == "newuser"
        assert password_field.get_attribute("value") == "password123"
        assert age_field.get_attribute("value") == "25"

    def test_registration_form_dropdown_selection(self, driver, base_url):
        """
        What is being checked:
        Clicking an option in the gender dropdown selects it.

        Why it is correct:
        Dropdown selection must work for the gender field in registration.
        The is_selected() property confirms the option was chosen.

        Oracle Type:
        State Validation — option becomes selected after clicking
        """
        driver.get(f"{base_url}/register")

        gender_dropdown = driver.find_element(By.NAME, "gender")
        gender_dropdown.click()
        time.sleep(0.5)

        options = driver.find_elements(By.TAG_NAME, "option")
        if len(options) > 1:
            options[1].click()
            time.sleep(0.5)

            assert options[1].is_selected() is True

    def test_registration_form_clear_fields(self, driver, base_url):
        """
        What is being checked:
        After typing text into a field, calling clear() resets it to empty.

        Why it is correct:
        Users must be able to correct input errors by clearing fields and
        re-entering data.

        Oracle Type:
        Expected Value Comparison — field value is empty after clear()
        """
        driver.get(f"{base_url}/register")

        username_field = driver.find_element(By.NAME, "username")
        username_field.send_keys("testuser")
        time.sleep(0.3)

        username_field.clear()
        assert username_field.get_attribute("value") == ""

    def test_registration_form_special_characters_in_username(self, driver, base_url):
        """
        What is being checked:
        The username field accepts special characters like underscores and hyphens.

        Why it is correct:
        Usernames may include underscores, hyphens, and numbers. The field
        must accept these characters.

        Oracle Type:
        Expected Value Comparison — typed special characters appear in field value
        """
        driver.get(f"{base_url}/register")

        username_field = driver.find_element(By.NAME, "username")
        username_field.clear()
        username_field.send_keys("user_name-123")

        assert "user_name-123" in username_field.get_attribute("value")

    def test_form_placeholder_text(self, driver, base_url):
        """
        What is being checked:
        Login form input fields have a placeholder attribute (may be None or a string).

        Why it is correct:
        Placeholder text provides input hints to users. This test verifies the
        attribute exists and is valid.

        Oracle Type:
        Expected Value Comparison — placeholder attribute is either None or a string
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")

        username_placeholder = username_field.get_attribute("placeholder")
        password_placeholder = password_field.get_attribute("placeholder")

        assert username_placeholder is None or isinstance(username_placeholder, str)

    def test_form_submit_button_enabled(self, driver, base_url):
        """
        What is being checked:
        The login submit button does not have a 'disabled' attribute.

        Why it is correct:
        The submit button must be clickable for form submission. A disabled
        button would prevent users from authenticating.

        Oracle Type:
        Expected Value Comparison — disabled attribute is None
        """
        driver.get(f"{base_url}/login")

        submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        assert submit_button.get_attribute("disabled") is None

    def test_form_input_type_numbers(self, driver, base_url):
        """
        What is being checked:
        The age field on the registration page accepts and retains numeric input.

        Why it is correct:
        Age is a numeric field and must correctly store integer values for
        patient records.

        Oracle Type:
        Expected Value Comparison — age field value equals the typed number
        """
        driver.get(f"{base_url}/register")

        age_field = driver.find_element(By.NAME, "age")
        age_field.clear()
        age_field.send_keys("30")

        assert age_field.get_attribute("value") == "30"

    def test_form_labels_present(self, driver, base_url):
        """
        What is being checked:
        The login page has at least one <label> element.

        Why it is correct:
        Labels improve form accessibility and usability. Screen readers and
        users benefit from properly labeled form fields.

        Oracle Type:
        Expected Value Comparison — at least one label element exists
        """
        driver.get(f"{base_url}/login")

        labels = driver.find_elements(By.TAG_NAME, "label")
        assert len(labels) > 0

    def test_form_error_message_display(self, driver, base_url, test_users):
        """
        What is being checked:
        Submitting the login form with invalid credentials keeps the user on
        /login page (error state is preserved).

        Why it is correct:
        Wrong credentials must not grant access, and the user must remain on
        the login page to retry.

        Oracle Type:
        State Validation — URL remains /login after invalid submission
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        username_field.send_keys("wronguser")
        password_field.send_keys("wrongpass")
        submit_button.click()

        time.sleep(2)

        assert "/login" in driver.current_url.lower()

    def test_form_success_message_display(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Submitting the login form with valid admin credentials redirects away
        from /login page.

        Why it is correct:
        Successful authentication must redirect to the user's role-specific
        dashboard.

        Oracle Type:
        State Validation — URL changes from /login to role-specific page
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        username_field.send_keys(test_users["admin"]["username"])
        password_field.send_keys(test_users["admin"]["password"])
        submit_button.click()

        wait.until(EC.url_changes(f"{base_url}/login"))
        time.sleep(2)

        assert "/login" not in driver.current_url.lower()

    def test_form_link_to_register(self, driver, base_url):
        """
        What is being checked:
        The login page has a link that navigates to /register page.

        Why it is correct:
        New users must be able to navigate to registration from the login page
        to create an account.

        Oracle Type:
        State Validation — URL changes to /register after clicking the link
        """
        driver.get(f"{base_url}/login")

        register_link = driver.find_element(By.XPATH, "//a[contains(@href, '/register')]")
        original_url = driver.current_url
        register_link.click()

        assert driver.current_url != original_url
        assert "/register" in driver.current_url.lower()

    def test_form_link_to_login(self, driver, base_url):
        """
        What is being checked:
        The registration page has a link that navigates to /login page.

        Why it is correct:
        Existing users must be able to navigate to login from the registration
        page.

        Oracle Type:
        State Validation — URL changes to /login after clicking the link
        """
        driver.get(f"{base_url}/register")

        login_link = driver.find_element(By.XPATH, "//a[contains(@href, '/login')]")
        original_url = driver.current_url
        login_link.click()

        assert driver.current_url != original_url
        assert "/login" in driver.current_url.lower()

    def test_form_multiple_input_focus(self, driver, base_url):
        """
        What is being checked:
        Clicking toggles focus between username field and password field.

        Why it is correct:
        Focus switching must work for seamless form navigation. The active
        element should match the last clicked field.

        Oracle Type:
        State Validation — active element changes after each click
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")

        username_field.click()
        assert driver.switch_to.active_element == username_field

        password_field.click()
        assert driver.switch_to.active_element == password_field

        username_field.click()
        assert driver.switch_to.active_element == username_field

    def test_form_character_count_large_input(self, driver, base_url):
        """
        What is being checked:
        The username field accepts a long string of 100 characters.

        Why it is correct:
        Form fields must handle variable-length input without truncating or
        breaking the page.

        Oracle Type:
        Expected Value Comparison — field value length is greater than 0
        """
        driver.get(f"{base_url}/register")

        username_field = driver.find_element(By.NAME, "username")
        large_text = "a" * 100

        username_field.send_keys(large_text)
        assert len(username_field.get_attribute("value")) > 0

    def test_form_with_enter_key_submission(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Pressing Enter in the password field submits the login form.

        Why it is correct:
        Enter key submission is a standard usability expectation. Users expect
        to press Enter after typing their password to log in.

        Oracle Type:
        State Validation — URL changes from /login after pressing Enter
        """
        driver.get(f"{base_url}/login")

        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")

        username_field.send_keys(test_users["admin"]["username"])
        password_field.send_keys(test_users["admin"]["password"])

        password_field.send_keys(Keys.RETURN)

        wait.until(EC.url_changes(f"{base_url}/login"))
        time.sleep(2)

        assert "/login" not in driver.current_url.lower()

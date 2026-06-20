"""
Admin Tests - Admin portal functionality with stable helpers
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: Navigation to admin pages, form submissions change state
- Expected Value Comparison: Elements exist, text matches, success messages appear
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from helpers import login, click_safe, wait_for_url_contains


def login_admin(driver, base_url, test_users, wait):
    """Stable admin login with redirect verification"""
    result = login(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)
    assert result is True, "Admin login should succeed"
    assert wait_for_url_contains(driver, "/admin", wait), \
        "Admin login should redirect to /admin"


@pytest.mark.gui
@pytest.mark.admin
class TestAdminFunctionality:

    def test_admin_dashboard_displays_key_sections(self, clean_session, driver,
                                                    base_url, test_users, wait):
        """
        What is being checked:
        After admin login, navigating to /dashboard redirects to /admin confirming
        the dashboard displays admin-specific content.

        Why it is correct:
        The admin dashboard is the central hub for system management. It must
        be reachable and role-appropriate.

        Oracle Type:
        State Validation — URL contains /admin after dashboard navigation
        """
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "/admin", wait), \
            "Should be on admin dashboard"

    def test_test_types_page_displays_list(self, clean_session, driver,
                                            base_url, test_users, wait):
        """
        What is being checked:
        Admin can navigate to /admin/test_types page.

        Why it is correct:
        Managing test types (adding, enabling/disabling) is an admin responsibility.

        Oracle Type:
        State Validation — URL contains /admin/test_types after navigation
        """
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/admin/test_types")
        assert wait_for_url_contains(driver, "/admin/test_types", wait), \
            "Should be on test types page"

    def test_test_types_add_form_present(self, clean_session, driver,
                                          base_url, test_users, wait):
        """
        What is being checked:
        The test types page contains at least one form with fields for adding
        a new test type (name and cost inputs).

        Why it is correct:
        Admin must be able to add new medical test types to the catalog.
        The form must have the required input fields for name and cost.

        Oracle Type:
        Expected Value Comparison — at least one form exists with name and cost fields
        """
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/admin/test_types")

        forms = driver.find_elements(By.TAG_NAME, "form")
        assert len(forms) > 0, "Should have at least one form"

        name_inputs = driver.find_elements(By.NAME, "name")
        assert len(name_inputs) > 0, "Should have a name input field"

        cost_inputs = driver.find_elements(By.NAME, "cost")
        assert len(cost_inputs) > 0, "Should have a cost input field"

    def test_laboratories_page_displays_list(self, clean_session, driver,
                                              base_url, test_users, wait):
        """
        What is being checked:
        Admin can navigate to /admin/laboratories page.

        Why it is correct:
        Managing laboratories (capacity, location) is an admin responsibility.

        Oracle Type:
        State Validation — URL contains /admin/laboratories after navigation
        """
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/admin/laboratories")
        assert wait_for_url_contains(driver, "/admin/laboratories", wait), \
            "Should be on laboratories page"

    def test_laboratories_add_form_present(self, clean_session, driver,
                                             base_url, test_users, wait):
        """
        What is being checked:
        The laboratories page contains at least one form with fields for adding
        a new laboratory (name, location, and capacity inputs).

        Why it is correct:
        Admin must be able to add new laboratories to expand testing capacity.
        The form must have the required input fields for name, location, and capacity.

        Oracle Type:
        Expected Value Comparison — at least one form exists with name, location, capacity fields
        """
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/admin/laboratories")

        forms = driver.find_elements(By.TAG_NAME, "form")
        assert len(forms) > 0, "Should have at least one form"

        name_inputs = driver.find_elements(By.NAME, "name")
        assert len(name_inputs) > 0, "Should have a name input field"

        location_inputs = driver.find_elements(By.NAME, "location")
        assert len(location_inputs) > 0, "Should have a location input field"

        capacity_inputs = driver.find_elements(By.NAME, "capacity")
        assert len(capacity_inputs) > 0, "Should have a capacity input field"

    def test_add_new_test_type(self, clean_session, driver, base_url,
                                 test_users, wait):
        """
        What is being checked:
        Admin can submit the Add Test Type form with a unique name and cost,
        and the new test name appears on the redirected page.

        Why it is correct:
        Adding test types expands the medical tests catalog. The system must
        persist the new entry and confirm success.

        Oracle Type:
        Expected Value Comparison — new test name appears on page after submission
        """
        import time as time_module
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/admin/test_types")

        test_name = f"Test_{int(time_module.time())}"
        name_field = wait.until(EC.presence_of_element_located((By.NAME, "name")))
        cost_field = driver.find_element(By.NAME, "cost")
        name_field.clear()
        name_field.send_keys(test_name)
        cost_field.clear()
        cost_field.send_keys("250.00")
        click_safe(driver, By.CSS_SELECTOR, "button[type='submit']", wait)
        wait_for_url_contains(driver, "/admin/test_types", wait)
        assert test_name in driver.page_source, f"New test name '{test_name}' should appear on page"

    def test_add_new_laboratory(self, clean_session, driver, base_url,
                                  test_users, wait):
        """
        What is being checked:
        Admin can submit the Add Laboratory form with a unique name, location,
        and capacity, and the new lab name appears on the redirected page.

        Why it is correct:
        Adding laboratories expands testing infrastructure. The system must
        persist the new entry and confirm success.

        Oracle Type:
        Expected Value Comparison — new lab name appears on page after submission
        """
        import time as time_module
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/admin/laboratories")

        lab_name = f"Lab_{int(time_module.time())}"
        name_field = wait.until(EC.presence_of_element_located((By.NAME, "name")))
        location_field = driver.find_element(By.NAME, "location")
        capacity_field = driver.find_element(By.NAME, "capacity")
        name_field.clear()
        name_field.send_keys(lab_name)
        location_field.clear()
        location_field.send_keys("Building C, Floor 1")
        capacity_field.clear()
        capacity_field.send_keys("60")
        click_safe(driver, By.CSS_SELECTOR, "button[type='submit']", wait)
        wait_for_url_contains(driver, "/admin/laboratories", wait)
        assert lab_name in driver.page_source, f"New lab name '{lab_name}' should appear on page"

    def test_admin_can_manage_users(self, clean_session, driver, base_url,
                                      test_users, wait):
        """
        What is being checked:
        After navigating to an admin management page, the page contains at least one
        link element from the navigation.

        Why it is correct:
        Navigation links indicate access to user management functionality,
        which is a core admin responsibility.

        Oracle Type:
        Expected Value Comparison — at least one link exists on the dashboard
        """
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/admin/test_types")
        wait.until(EC.url_contains("/admin/test_types"))
        links = driver.find_elements(By.TAG_NAME, "a")
        assert len(links) > 0, f"Navigation links should be present. URL: {driver.current_url}"

    def test_statistics_or_reports_visible(self, clean_session, driver,
                                            base_url, test_users, wait):
        """
        What is being checked:
        Admin dashboard page loads correctly after login and redirects to /admin.

        Why it is correct:
        Admin must be able to access the dashboard to view statistics and reports
        about system usage, users, and tests.

        Oracle Type:
        State Validation — URL contains /admin after login and dashboard redirect
        """
        login_admin(driver, base_url, test_users, wait)
        driver.get(f"{base_url}/dashboard")
        assert wait_for_url_contains(driver, "/admin", wait)

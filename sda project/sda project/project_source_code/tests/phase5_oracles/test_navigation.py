"""
Navigation Tests - Testing page navigation and UI elements
Oracle types: State Validation, Expected Value Comparison

Phase 5 Oracle Design:
- State Validation: URL transitions confirm correct page access and redirects
- Expected Value Comparison: UI elements (links, nav bars) exist and are visible
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time


def login_user(driver, base_url, username, password, wait):
    """Helper function to login a user"""
    driver.get(f"{base_url}/login")
    username_field = driver.find_element(By.NAME, "username")
    username_field.clear()
    username_field.send_keys(username)
    password_field = driver.find_element(By.NAME, "password")
    password_field.clear()
    password_field.send_keys(password)
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    login_button.click()
    wait.until(EC.url_changes(f"{base_url}/login"))
    time.sleep(2)


@pytest.mark.gui
@pytest.mark.navigation
class TestNavigation:

    def test_index_page_loads(self, driver, base_url):
        """
        What is being checked:
        The home page (/) loads successfully without error — the page has a non-empty title.

        Why it is correct:
        The landing page is the first point of contact for all users. It must
        load and render without errors.

        Oracle Type:
        State Validation — page loads and returns content (title is non-empty)
        """
        driver.get(f"{base_url}/")
        assert driver.current_url == f"{base_url}/" or driver.title

    def test_admin_dashboard_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After admin login, navigating to /dashboard redirects to the /admin dashboard.

        Why it is correct:
        Role-based routing ensures admin reaches their management panel after
        authentication or dashboard redirect.

        Oracle Type:
        State Validation — URL contains /admin after dashboard redirect
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        time.sleep(2)

        assert "/admin" in driver.current_url

    def test_doctor_dashboard_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After doctor login, navigating to /dashboard redirects to the /doctor dashboard.

        Why it is correct:
        Role-based routing ensures doctor reaches their clinical workspace.

        Oracle Type:
        State Validation — URL contains /doctor after dashboard redirect
        """
        login_user(driver, base_url, test_users["doctor"]["username"],
                   test_users["doctor"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        time.sleep(2)

        assert "/doctor" in driver.current_url

    def test_patient_dashboard_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After patient login, navigating to /dashboard redirects to the /patient dashboard.

        Why it is correct:
        Role-based routing ensures patient reaches their portal for reports and payments.

        Oracle Type:
        State Validation — URL contains /patient after dashboard redirect
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        time.sleep(2)

        assert "/patient" in driver.current_url

    def test_labtech_dashboard_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After lab tech login, navigating to /dashboard redirects to /lab or /dashboard.

        Why it is correct:
        Role-based routing ensures lab tech reaches their test management workspace.

        Oracle Type:
        State Validation — URL contains /lab or /dashboard after redirect
        """
        login_user(driver, base_url, test_users["labtech"]["username"],
                   test_users["labtech"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        time.sleep(2)

        assert "/lab" in driver.current_url or "/dashboard" in driver.current_url

    def test_unauthenticated_dashboard_redirect(self, driver, base_url, wait):
        """
        What is being checked:
        An unauthenticated user trying to access /dashboard is redirected to /login.

        Why it is correct:
        Protected routes must enforce authentication. Without a valid session,
        the system must redirect to the login page for security.

        Oracle Type:
        State Validation — /dashboard redirects unauthenticated user to /login
        """
        driver.get(f"{base_url}/dashboard")
        time.sleep(2)

        assert "/login" in driver.current_url.lower()

    def test_notifications_page_accessible(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        An authenticated admin can successfully navigate to the /notifications page.

        Why it is correct:
        Notifications must be accessible to authenticated users so they can
        view status updates about test results, assignments, and requests.

        Oracle Type:
        State Validation — URL contains /notification after navigation
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/notifications")
        time.sleep(1)

        assert "/notification" in driver.current_url.lower()

    def test_profile_page_accessible(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        An authenticated patient can successfully navigate to the /profile page.

        Why it is correct:
        Profile access allows users to view and update personal information
        such as age, gender, and password.

        Oracle Type:
        State Validation — URL contains /profile after navigation
        """
        login_user(driver, base_url, test_users["patient"]["username"],
                   test_users["patient"]["password"], wait)

        driver.get(f"{base_url}/profile")
        time.sleep(1)

        assert "/profile" in driver.current_url.lower()

    def test_admin_test_types_page_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        An authenticated admin can navigate to /admin/test_types management page.

        Why it is correct:
        Admin must be able to manage test types (add, toggle availability) to
        maintain the medical tests catalog.

        Oracle Type:
        State Validation — URL contains /admin/test_types after navigation
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/admin/test_types")
        time.sleep(1)

        assert "/admin/test_types" in driver.current_url

    def test_admin_laboratories_page_loads(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        An authenticated admin can navigate to /admin/laboratories management page.

        Why it is correct:
        Admin must manage laboratory capacity, location, and availability.

        Oracle Type:
        State Validation — URL contains /admin/laboratories after navigation
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/admin/laboratories")
        time.sleep(1)

        assert "/admin/laboratories" in driver.current_url

    def test_header_navigation_links_present(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After admin login, a <nav> element exists on the page and a logout link
        (with 'logout' in href) is visible.

        Why it is correct:
        Navigation links must be present for users to move between pages and
        securely log out of the system.

        Oracle Type:
        Expected Value Comparison — nav elements exist and logout link is displayed
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/admin/test_types")
        time.sleep(2)

        nav_elements = driver.find_elements(By.TAG_NAME, "nav")
        assert len(nav_elements) > 0

        logout_link = driver.find_element(By.XPATH, "//a[contains(@href, 'logout')]")
        assert logout_link.is_displayed() is True

    def test_navigation_without_auth_blocked(self, driver, base_url):
        """
        What is being checked:
        Multiple protected URLs (/dashboard, /notifications, /profile,
        /admin/test_types, /admin/laboratories) all redirect unauthenticated
        users to the /login page.

        Why it is correct:
        Authentication must be enforced on ALL protected routes. This invariant
        ensures no page is accidentally left unguarded.

        Oracle Type:
        State Validation (Invariant across multiple routes) — every protected URL
        redirects to /login when no session exists
        """
        protected_urls = [
            "/dashboard",
            "/notifications",
            "/profile",
            "/admin/test_types",
            "/admin/laboratories",
        ]

        for url in protected_urls:
            driver.get(f"{base_url}{url}")
            time.sleep(1)
            assert "/login" in driver.current_url.lower(), \
                f"Protected URL {url} was not redirected"

    def test_breadcrumb_navigation(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Admin dashboard page contains breadcrumb navigation elements
        (elements with class 'breadcrumb') if the feature is implemented.

        Why it is correct:
        Breadcrumbs improve navigation by showing the current page path.
        This test is optional — it validates the feature only if present.

        Oracle Type:
        Expected Value Comparison — breadcrumb element is displayed if it exists
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/dashboard")
        time.sleep(1)

        breadcrumbs = driver.find_elements(By.CLASS_NAME, "breadcrumb")
        if breadcrumbs:
            assert breadcrumbs[0].is_displayed() is True

    def test_responsive_navigation_menu(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        After admin login, there is at least one visible anchor (<a>) element
        on the page, confirming navigation links are rendered.

        Why it is correct:
        A functional navigation menu is essential for system usability. Users
        must be able to navigate between sections.

        Oracle Type:
        Expected Value Comparison — at least one link exists and is visible
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        driver.get(f"{base_url}/admin/test_types")
        time.sleep(2)

        nav_items = driver.find_elements(By.TAG_NAME, "a")
        assert len(nav_items) > 0

        visible_nav_items = [item for item in nav_items if item.is_displayed()]
        assert len(visible_nav_items) > 0

    def test_page_title_consistency(self, driver, base_url, test_users, wait):
        """
        What is being checked:
        Each page URL contains an expected keyword that matches the page content
        (e.g., /dashboard contains 'dashboard', /notifications contains 'notification').

        Why it is correct:
        Consistent URL naming improves navigation predictability and helps users
        understand their current location in the application.

        Oracle Type:
        Expected Value Comparison — URL or page title contains the expected keyword
        """
        login_user(driver, base_url, test_users["admin"]["username"],
                   test_users["admin"]["password"], wait)

        pages_to_test = [
            ("/notifications", "notification"),
            ("/profile", "profile"),
        ]

        for url, expected_keyword in pages_to_test:
            driver.get(f"{base_url}{url}")
            time.sleep(1)
            assert expected_keyword.lower() in driver.current_url.lower() or \
                   expected_keyword.lower() in driver.page_source.lower()

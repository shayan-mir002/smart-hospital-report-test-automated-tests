"""
web_utils.py - Browser Automation Helpers (Selenium + Playwright)
==================================================================
Purpose:
    Provides stable, reusable wrappers for browser interactions.
    Supports both Selenium WebDriver and Playwright.

Guideline:
    - No hardcoded selectors, URLs, or credentials — all come from
      config.settings or passed as parameters.
    - Each function handles its own waits and error recovery.
"""

import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException,
)


def click_safe(driver, by, value, wait):
    """
    Click an element using JavaScript to avoid interception errors.

    Oracle Type: State Validation
    Why: Standard Selenium click fails when elements overlap
         or are animated. JS click bypasses these issues.
    """
    try:
        elem = wait.until(EC.element_to_be_clickable((by, value)))
        driver.execute_script("arguments[0].click();", elem)
    except Exception:
        _fallback_click(driver, by, value)


def _fallback_click(driver, by, value):
    """Fallback: use raw JavaScript when Selenium click fails."""
    if by == By.CSS_SELECTOR:
        driver.execute_script(f"document.querySelector('{value}').click()")
    elif by == By.NAME:
        driver.execute_script(
            f"document.querySelector('[name=\"{value}\"]').click()"
        )
    elif by == By.XPATH:
        driver.execute_script(
            "document.evaluate('" + value + "', document, null, "
            "XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click()"
        )


def fill_input(driver, by, value, text, wait):
    """
    Clear and fill an input field safely.

    Oracle Type: State Validation
    Why: Prevents race conditions between clear() and send_keys().
    """
    try:
        elem = wait.until(EC.presence_of_element_located((by, value)))
        elem.clear()
        elem.send_keys(text)
    except Exception:
        raise


def select_dropdown(driver, by, value, option_text, wait):
    """
    Select a dropdown option by visible text.

    Oracle Type: State Validation
    Why: Dropdowns need special handling via Select class.
    """
    elem = wait.until(EC.presence_of_element_located((by, value)))
    Select(elem).select_by_visible_text(option_text)


def get_text(driver, by, value, wait):
    """
    Safely retrieve text from an element.

    Oracle Type: Expected Value Comparison
    Returns: String (empty if element not found).
    """
    try:
        elem = wait.until(EC.presence_of_element_located((by, value)))
        return elem.text
    except Exception:
        return ""


def is_present(driver, by, value, wait):
    """
    Check if an element exists on the page.

    Oracle Type: Expected Value Comparison
    Returns: bool.
    """
    try:
        wait.until(EC.presence_of_element_located((by, value)))
        return True
    except Exception:
        return False


def wait_for_url_contains(driver, text, wait):
    """
    Wait until URL contains specified text.

    Oracle Type: State Validation
    Why: Replaces hardcoded time.sleep() for page transitions.
    """
    try:
        wait.until(lambda d: text in d.current_url)
        return True
    except Exception:
        return False


def wait_for_url_matches(driver, pattern, wait):
    """
    Wait until URL matches a regex pattern.

    Oracle Type: State Validation
    """
    import re
    try:
        wait.until(lambda d: re.search(pattern, d.current_url) is not None)
        return True
    except Exception:
        return False


def take_screenshot(driver, filepath):
    """
    Capture a screenshot for debugging.

    Oracle Type: State Validation (documentation)
    """
    driver.save_screenshot(str(filepath))


def login(driver, base_url, username, password, wait):
    """
    Log in via HTTP POST and inject session cookie into browser.

    Oracle Type: State Validation
    Why: Login is the gate to all features. Uses direct HTTP POST to
         avoid browser form submission flakiness.
    """
    try:
        http = requests.Session()
        resp = http.post(
            f"{base_url}/login",
            data={"username": username, "password": password},
            allow_redirects=False,
            timeout=10,
        )
        if resp.status_code == 302:
            driver.get(f"{base_url}/login")
            driver.delete_all_cookies()
            for cookie in http.cookies:
                driver.add_cookie({
                    "name": cookie.name,
                    "value": cookie.value,
                    "path": cookie.path or "/",
                })
            redirect = f"{base_url}{resp.headers['Location']}"
            driver.get(redirect)
            wait.until(lambda d: "/login" not in d.current_url)
            return True
        return _browser_login(driver, base_url, username, password, wait)
    except Exception:
        return _browser_login(driver, base_url, username, password, wait)


def _browser_login(driver, base_url, username, password, wait):
    """Fallback: form-based login when HTTP POST fails."""
    from selenium.webdriver.common.keys import Keys
    driver.get(f"{base_url}/login")
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    driver.find_element(By.NAME, "username").clear()
    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys(password, Keys.ENTER)
    try:
        wait.until(lambda d: "/login" not in d.current_url)
        return True
    except Exception:
        return False


class BrowserActions:
    """
    Convenience class wrapping common browser interactions.

    Usage:
        actions = BrowserActions(driver, wait)
        actions.click(By.ID, "submit-btn")
        actions.fill(By.NAME, "username", "admin")
    """

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def click(self, by, value):
        click_safe(self.driver, by, value, self.wait)

    def fill(self, by, value, text):
        fill_input(self.driver, by, value, text, self.wait)

    def select(self, by, value, option_text):
        select_dropdown(self.driver, by, value, option_text, self.wait)

    def text(self, by, value):
        return get_text(self.driver, by, value, self.wait)

    def present(self, by, value):
        return is_present(self.driver, by, value, self.wait)

    def screenshot(self, filename):
        take_screenshot(self.driver, filename)

    def wait_for_url(self, text):
        return wait_for_url_contains(self.driver, text, self.wait)

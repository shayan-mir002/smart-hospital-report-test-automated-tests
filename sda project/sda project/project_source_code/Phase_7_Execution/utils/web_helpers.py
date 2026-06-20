"""
web_helpers.py - Phase 7 Stable WebDriver Helpers
===================================================
Purpose:
    Reusable, non-flaky browser interaction functions with logging.

Phase 7 Requirement: Repeatable and stable (non-flaky) tests.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException


def click_safe(driver, by, value, wait, logger=None):
    """
    Click using JavaScript to avoid interception errors.

    Oracle Type: State Validation
    Why: Standard Selenium click fails on overlapping/animated elements.
    """
    try:
        elem = wait.until(EC.element_to_be_clickable((by, value)))
        driver.execute_script("arguments[0].click();", elem)
        if logger:
            logger.info(f"  Clicked: {value}")
    except Exception as e:
        _fallback_click(driver, by, value)
        if logger:
            logger.warning(f"  Click fallback used for: {value} — {e}")


def _fallback_click(driver, by, value):
    """JavaScript-only click fallback."""
    if by == By.CSS_SELECTOR:
        driver.execute_script(f"document.querySelector('{value}').click()")
    elif by == By.NAME:
        driver.execute_script(f"document.querySelector('[name=\"{value}\"]').click()")
    elif by == By.XPATH:
        driver.execute_script(
            "document.evaluate('" + value + "', document, null, "
            "XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click()"
        )


def fill_input(driver, by, value, text, wait, logger=None):
    """
    Clear and fill an input with explicit wait.

    Oracle Type: State Validation
    """
    try:
        elem = wait.until(EC.presence_of_element_located((by, value)))
        elem.clear()
        elem.send_keys(text)
        if logger:
            logger.info(f"  Filled {value} = '{text[:20]}...' " if len(text) > 20 else f"  Filled {value} = '{text}'")
    except TimeoutException:
        raise AssertionError(f"Input field '{value}' not found")


def login(driver, base_url, username, password, wait, logger=None):
    """
    Stable login via HTTP POST + cookie injection.

    Phase 7 Requirement: Repeatable — avoids browser form flakiness.
    """
    import requests
    from selenium.webdriver.common.keys import Keys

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
            if logger:
                logger.info(f"  Login successful as '{username}'")
            return True
        return _browser_login(driver, base_url, username, password)
    except Exception:
        return _browser_login(driver, base_url, username, password)


def _browser_login(driver, base_url, username, password):
    """Fallback login via form submission."""
    from selenium.webdriver.common.keys import Keys
    driver.get(f"{base_url}/login")
    driver.find_element(By.NAME, "username").clear()
    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys(password, Keys.ENTER)
    return "/login" not in driver.current_url


def screenshot(driver, filepath):
    """Capture screenshot for documentation."""
    driver.save_screenshot(str(filepath))

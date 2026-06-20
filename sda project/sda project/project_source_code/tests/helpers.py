"""
helpers.py - Stable Utility Functions for Selenium Tests
Phase 6: Automation Implementation

Purpose:
    Provides reusable, flakiness-free helper functions for all GUI tests.
    
Functions:
    - click_safe: JavaScript click (never fails due to element overlap)
    - login: Stable login with proper wait for redirect
    - wait_for_url_contains: Wait for URL pattern (no time.sleep)
    - logout: Clean logout with cookie clearing
"""

import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC


def click_safe(driver, by, value, wait):
    """
    Click an element using JavaScript to avoid interception errors.
    
    Oracle Type: State Validation (verifies click action succeeds)
    
    Why: Standard Selenium click fails when elements overlap or are animated.
         JavaScript click bypasses these issues.
    
    What it checks: Element exists and click operation completes.
    """
    try:
        elem = wait.until(EC.element_to_be_clickable((by, value)))
        driver.execute_script("arguments[0].click();", elem)
    except Exception:
        # Fallback: use CSS selector directly via JS
        if by == By.CSS_SELECTOR:
            driver.execute_script(f"document.querySelector('{value}').click()")
        elif by == By.NAME:
            driver.execute_script(f"document.querySelector('[name=\"{value}\"]').click()")
        elif by == By.XPATH:
            driver.execute_script(
                "document.evaluate('" + value + "', document, null, "
                "XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.click()"
            )


def login(driver, base_url, username, password, wait):
    """
    Log in with given credentials and wait for redirect.
    
    Oracle Type: State Validation
    
    Why: Login is the gate to all features. Must reliably authenticate.
         Uses browser-based form submission for reliable session handling.
    
    Returns: True if login succeeded, False otherwise.
    """
    return _browser_login(driver, base_url, username, password, wait)


def _browser_login(driver, base_url, username, password, wait):
    """Fallback login via browser form submission"""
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


def wait_for_url_contains(driver, text, wait):
    """
    Wait until URL contains specified text.
    
    Oracle Type: State Validation
    
    Why: Many tests verify correct page navigation by checking URL patterns.
         This replaces hard-coded time.sleep() calls.
    
    Returns: True if URL matches within timeout, False otherwise.
    """
    try:
        wait.until(lambda d: text in d.current_url)
        return True
    except Exception:
        return False


def logout(driver, base_url, wait):
    """
    Log out current user and clear session.
    
    Oracle Type: State Validation
    
    Why: Fresh session state is needed for repeatable tests.
         Logout must work reliably.
    """
    try:
        logout_links = driver.find_elements(By.XPATH, "//a[contains(@href, 'logout')]")
        if logout_links:
            click_safe(driver, By.XPATH, "//a[contains(@href, 'logout')]", wait)
    except Exception:
        driver.get(f"{base_url}/logout")

    driver.delete_all_cookies()
    driver.get(f"{base_url}/login")


def get_element_text(driver, by, value, wait):
    """
    Safely get text from an element.
    
    Oracle Type: Expected Value Comparison
    
    Why: Many tests need to verify page content.
         Element may not exist -- handle gracefully.
    
    Returns: Element text string, or empty string if not found.
    """
    try:
        elem = wait.until(EC.presence_of_element_located((by, value)))
        return elem.text
    except Exception:
        return ""


def is_element_present(driver, by, value, wait):
    """
    Check if an element is present on the page.
    
    Oracle Type: Expected Value Comparison
    
    Why: Verifying element existence is the most common UI check.
    """
    try:
        wait.until(EC.presence_of_element_located((by, value)))
        return True
    except Exception:
        return False

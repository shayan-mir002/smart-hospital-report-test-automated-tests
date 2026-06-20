"""
assertions.py - Phase 7 Robust Assertion Helpers
==================================================
Purpose:
    Provides stable assertion wrappers that log results, capture
    screenshots on failure, and support retry for flaky scenarios.

Phase 7 Requirements:
    - Assertions must be meaningful and logged.
    - Tests must be repeatable and stable (non-flaky).
"""

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
)


def assert_url_contains(driver, text, wait, logger, test_name=""):
    """
    Assert URL contains expected text with explicit wait.

    Oracle Type: State Validation
    Why: Replaces flaky time.sleep() with proper waiting.
    """
    try:
        wait.until(lambda d: text in d.current_url)
        logger.info(f"PASS     {test_name} | URL contains '{text}'")
        return True
    except Exception:
        current = driver.current_url
        logger.error(f"FAIL     {test_name} | Expected '{text}' in URL, got '{current}'")
        raise AssertionError(f"URL '{current}' does not contain '{text}'")


def assert_element_present(driver, by, value, wait, logger, test_name=""):
    """
    Assert element exists on the page with explicit wait.

    Oracle Type: Expected Value Comparison
    Why: Verifies page content without hardcoded sleeps.
    """
    try:
        wait.until(EC.presence_of_element_located((by, value)))
        logger.info(f"PASS     {test_name} | Element '{value}' is present")
        return True
    except Exception:
        logger.error(f"FAIL     {test_name} | Element '{value}' not found")
        raise AssertionError(f"Element ({by}, {value}) not found")


def assert_text_in_page(driver, text, logger, test_name=""):
    """
    Assert text appears in page source.

    Oracle Type: Expected Value Comparison
    Why: Verifies error messages, flash messages, and labels.
    """
    page_text = driver.page_source
    if text in page_text:
        logger.info(f"PASS     {test_name} | Text '{text}' found in page")
        return True
    else:
        logger.error(f"FAIL     {test_name} | Text '{text}' not found in page")
        raise AssertionError(f"Text '{text}' not found in page")


def assert_flash_message(driver, expected_text, logger, test_name=""):
    """
    Assert a flash message with expected text is displayed.

    Oracle Type: Expected Value Comparison
    Why: Flash messages confirm server-side actions.
    """
    try:
        alerts = driver.find_elements(By.CSS_SELECTOR, ".alert")
        for alert in alerts:
            if expected_text in alert.text:
                logger.info(f"PASS     {test_name} | Flash: '{expected_text}'")
                return True
        logger.error(f"FAIL     {test_name} | Flash '{expected_text}' not found")
        raise AssertionError(f"Flash message '{expected_text}' not displayed")
    except Exception as e:
        logger.error(f"FAIL     {test_name} | Flash check error: {e}")
        raise


def assert_table_has_rows(driver, logger, test_name=""):
    """
    Assert that at least one <tr> exists in a <table>.

    Oracle Type: State Validation
    Why: Verifies data is displayed in tabular format.
    """
    try:
        rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        count = len(rows)
        if count > 0:
            logger.info(f"PASS     {test_name} | Table has {count} row(s)")
            return True
        logger.error(f"FAIL     {test_name} | Table has 0 rows")
        raise AssertionError("Table is empty")
    except NoSuchElementException:
        logger.error(f"FAIL     {test_name} | No table found on page")
        raise


def assert_status_code(resp, expected, logger, test_name=""):
    """
    Assert HTTP response status code.

    Oracle Type: Expected Value Comparison
    Why: API endpoint tests verify correct HTTP semantics.
    """
    actual = resp.status_code
    if actual == expected:
        logger.info(f"PASS     {test_name} | HTTP {actual} == {expected}")
        return True
    logger.error(f"FAIL     {test_name} | HTTP {actual} != expected {expected}")
    raise AssertionError(f"Status code {actual} != {expected}")


def retry_assert(assert_fn, max_retries=3, delay=1, *args, **kwargs):
    """
    Retry an assertion for flaky scenarios.

    Phase 7 Requirement: Stable, non-flaky tests.
    Why: Some elements may take time to render after page transitions.
    """
    last_exception = None
    for attempt in range(max_retries):
        try:
            return assert_fn(*args, **kwargs)
        except (AssertionError, TimeoutException, NoSuchElementException) as e:
            last_exception = e
            if attempt < max_retries - 1:
                time.sleep(delay)
    raise last_exception

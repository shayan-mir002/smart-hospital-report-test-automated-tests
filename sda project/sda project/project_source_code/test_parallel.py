"""
Selenium Grid Parallel Execution Test
Runs Chrome and Edge simultaneously on the Hospital Management System
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from concurrent.futures import ThreadPoolExecutor, as_completed

APP_URL = "http://localhost:5000"
GRID_URL = "http://localhost:4444"


def run_chrome():
    options = ChromeOptions()
    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )
    driver.get(APP_URL)
    title = driver.title
    print(f"[CHROME] Session ID: {driver.session_id}")
    print(f"[CHROME] Page Title: {title}")
    driver.quit()
    return ("Chrome", title)


def run_edge():
    options = EdgeOptions()
    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )
    driver.get(APP_URL)
    title = driver.title
    print(f"[EDGE] Session ID: {driver.session_id}")
    print(f"[EDGE] Page Title: {title}")
    driver.quit()
    return ("Edge", title)


if __name__ == "__main__":
    print(f"Grid URL: {GRID_URL}")
    print(f"App URL: {APP_URL}")
    print("Launching Chrome and Edge in parallel via Selenium Grid...\n")

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = {
            executor.submit(run_chrome): "Chrome",
            executor.submit(run_edge): "Edge",
        }
        for future in as_completed(futures):
            browser, title = future.result()
            status = "PASS" if title else "FAIL"
            print(f"\n[{status}] {browser} executed successfully - Title: \"{title}\"")

    print("\nBoth browsers completed. Check Grid UI at http://localhost:4444 for session details.")
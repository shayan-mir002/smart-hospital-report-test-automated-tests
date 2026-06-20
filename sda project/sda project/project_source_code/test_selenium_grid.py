"""
Selenium Grid Test - Verify Grid connectivity and parallel execution
Runs Chrome and Edge simultaneously via Selenium Grid
Run: python test_selenium_grid.py
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from concurrent.futures import ThreadPoolExecutor, as_completed

APP_URL = "http://localhost:5000"
GRID_URL = "http://localhost:4444"


def run_chrome():
    options = ChromeOptions()
    options.set_capability("browserName", "chrome")
    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )
    driver.get(APP_URL)
    title = driver.title
    print(f"[CHROME] Session: {driver.session_id}")
    print(f"[CHROME] Title: \"{title}\"")
    driver.quit()
    return ("Chrome", title)


def run_edge():
    options = EdgeOptions()
    options.set_capability("browserName", "MicrosoftEdge")
    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )
    driver.get(APP_URL)
    title = driver.title
    print(f"[EDGE] Session: {driver.session_id}")
    print(f"[EDGE] Title: \"{title}\"")
    driver.quit()
    return ("Edge", title)


def main():
    print("=" * 50)
    print("  Selenium Grid Parallel Execution Test")
    print("=" * 50)
    print(f"  Grid URL : {GRID_URL}")
    print(f"  App URL  : {APP_URL}")
    print(f"  Browsers : Chrome + Edge")
    print("=" * 50)

    with ThreadPoolExecutor(max_workers=2) as executor:
        chrome_future = executor.submit(run_chrome)
        edge_future = executor.submit(run_edge)

        for future in as_completed([chrome_future, edge_future]):
            browser, title = future.result()
            status = "PASS" if title else "FAIL"
            print(f"\n  [{status}] {browser}: \"{title}\"")

    print("=" * 50)
    print("  Both browsers completed successfully!")
    print("  Check Grid UI: http://localhost:4444")
    print("=" * 50)


if __name__ == "__main__":
    main()

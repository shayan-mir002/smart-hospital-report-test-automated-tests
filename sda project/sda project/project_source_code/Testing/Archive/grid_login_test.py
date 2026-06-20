from selenium import webdriver
from selenium.webdriver.common.by import By
from concurrent.futures import ThreadPoolExecutor

GRID_URL = "http://localhost:4444"

def run_test(browser):

    options = None

    if browser == "chrome":
        options = webdriver.ChromeOptions()

    elif browser == "edge":
        options = webdriver.EdgeOptions()

    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )

    try:
        driver.get("http://localhost:5000")

        print(f"\n[{browser.upper()}]")
        print("Title:", driver.title)

        if "Smart Hospital" in driver.title:
            print(f"{browser} PASS")
        else:
            print(f"{browser} FAIL")

    except Exception as e:
        print(f"{browser} FAIL")
        print(e)

    finally:
        driver.quit()

with ThreadPoolExecutor(max_workers=2) as executor:
    executor.submit(run_test, "chrome")
    executor.submit(run_test, "edge")
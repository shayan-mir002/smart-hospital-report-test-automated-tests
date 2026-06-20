from concurrent.futures import ThreadPoolExecutor
from selenium import webdriver

GRID_URL = "http://localhost:4444"

def chrome_test():
    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=webdriver.ChromeOptions()
    )

    driver.get("https://google.com")
    print("Chrome:", driver.title)
    driver.quit()

def edge_test():
    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=webdriver.EdgeOptions()
    )

    driver.get("https://google.com")
    print("Edge:", driver.title)
    driver.quit()

with ThreadPoolExecutor(max_workers=2) as executor:
    executor.submit(chrome_test)
    executor.submit(edge_test)
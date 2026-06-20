from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

BASE_URL = "http://127.0.0.1:5000"

opts = Options()
opts.add_argument('--headless=new')
opts.add_argument('--no-sandbox')
opts.add_argument('--window-size=1366,768')
driver = webdriver.Chrome(options=opts)
wait = WebDriverWait(driver, 10)

passed = 0
failed = 0

def run_test(name, func):
    global passed, failed
    try:
        func()
        print(f"[PASS] {name}")
        passed += 1
    except Exception as e:
        print(f"[FAIL] {name} -> {e}")
        failed += 1

def tc01():
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    wait.until(EC.presence_of_element_located((By.NAME, "password")))

def tc02():
    driver.find_element(By.NAME, "username").send_keys("doctor")
    driver.find_element(By.NAME, "password").send_keys("password")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait.until(EC.url_contains("/doctor"))
    assert "Doctor" in driver.page_source

def tc03():
    driver.get(f"{BASE_URL}/doctor?search_query=patient")
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "form")))

def tc04():
    diag = wait.until(EC.presence_of_element_located((By.NAME, "diagnosis")))
    diag.send_keys("CBC Test")
    notes = driver.find_element(By.NAME, "treatment_notes")
    notes.send_keys("Blood Analysis")

def tc05():
    submit = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
    time.sleep(0.3)
    submit.click()
    time.sleep(2)

def tc06():
    driver.get(f"{BASE_URL}/logout")
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("labtech")
    driver.find_element(By.NAME, "password").send_keys("password")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait.until(EC.url_contains("/lab"))

def tc07():
    driver.get(f"{BASE_URL}/lab/test_history")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

print("===== SHRTMS TEST SUITE =====")

run_test("TC01 Login Page", tc01)
run_test("TC02 Doctor Login", tc02)
run_test("TC03 Patient Search", tc03)
run_test("TC04 Create Test Request", tc04)
run_test("TC05 Submit Request", tc05)
run_test("TC06 Lab Dashboard", tc06)
run_test("TC07 Billing Page", tc07)

print("\n====================")
print("TOTAL:", passed + failed)
print("PASSED:", passed)
print("FAILED:", failed)
print("====================")

driver.quit()

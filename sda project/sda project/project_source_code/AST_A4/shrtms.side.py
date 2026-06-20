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

def tc01_login_page():
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    wait.until(EC.presence_of_element_located((By.NAME, "password")))
    assert "Login" in driver.title or "login" in driver.current_url

def tc02_doctor_login():
    driver.find_element(By.NAME, "username").send_keys("doctor")
    driver.find_element(By.NAME, "password").send_keys("password")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait.until(EC.url_contains("/doctor"))
    assert "Doctor" in driver.page_source or "doctor" in driver.current_url

def tc03_patient_search():
    driver.get(f"{BASE_URL}/doctor?search_query=patient")
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "form")))
    assert "patient" in driver.page_source.lower() or "search" in driver.page_source.lower()

def tc04_create_request():
    diag = wait.until(EC.presence_of_element_located((By.NAME, "diagnosis")))
    diag.send_keys("CBC test")
    notes = driver.find_element(By.NAME, "treatment_notes")
    notes.send_keys("Blood test needed")

def tc05_submit_request():
    submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
    time.sleep(0.3)
    submit_btn.click()
    time.sleep(2)

def tc06_lab_login():
    driver.get(f"{BASE_URL}/logout")
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("labtech")
    driver.find_element(By.NAME, "password").send_keys("password")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait.until(EC.url_contains("/lab"))
    assert "Lab" in driver.page_source or "lab" in driver.current_url

def tc07_lab_page():
    driver.get(f"{BASE_URL}/lab/test_history")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

print("===== SHRTMS SIDE TEST SUITE =====")

run_test("TC01 Login Page Load", tc01_login_page)
run_test("TC02 Doctor Login", tc02_doctor_login)
run_test("TC03 Patient Search", tc03_patient_search)
run_test("TC04 Create Test Request", tc04_create_request)
run_test("TC05 Submit Request", tc05_submit_request)
run_test("TC06 Lab Login", tc06_lab_login)
run_test("TC07 Lab Test History", tc07_lab_page)

print("\n====================")
print("TOTAL:", passed + failed)
print("PASSED:", passed)
print("FAILED:", failed)
print("====================")

driver.quit()

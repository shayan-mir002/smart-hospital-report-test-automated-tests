"""
take_screenshots.py - Capture screenshots of key Phase 6 pages
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

BASE = "http://localhost:5000"
SCR = "screenshots"
os.makedirs(SCR, exist_ok=True)

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 10)

shots = []

# 1. Login page
driver.get(f"{BASE}/login")
time.sleep(1)
driver.save_screenshot(f"{SCR}/01_login_page.png")
shots.append("01_login_page.png")
print("1/9 Login page captured")

# 2. Admin dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").send_keys("admin")
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/02_admin_dashboard.png")
shots.append("02_admin_dashboard.png")
print("2/9 Admin dashboard captured")

# 3. Doctor dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("doctor")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/03_doctor_dashboard.png")
shots.append("03_doctor_dashboard.png")
print("3/9 Doctor dashboard captured")

# 4. Patient dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("patient")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/04_patient_dashboard.png")
shots.append("04_patient_dashboard.png")
print("4/9 Patient dashboard captured")

# 5. Lab dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("labtech")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/05_lab_dashboard.png")
shots.append("05_lab_dashboard.png")
print("5/9 Lab dashboard captured")

# 6. Lab pending tests
driver.get(f"{BASE}/lab/pending")
time.sleep(2)
driver.save_screenshot(f"{SCR}/06_lab_pending_tests.png")
shots.append("06_lab_pending_tests.png")
print("6/9 Lab pending tests captured")

# 7. Register page
driver.get(f"{BASE}/register")
time.sleep(1)
driver.save_screenshot(f"{SCR}/07_register_page.png")
shots.append("07_register_page.png")
print("7/9 Register page captured")

# 8. Invalid login
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("admin")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("wrongpassword")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/08_invalid_login.png")
shots.append("08_invalid_login.png")
print("8/9 Invalid login captured")

# 9. Test report
report_path = os.path.abspath(f"{SCR}/../reports/phase6_test_report.html")
driver.get("file:///" + report_path.replace("\\", "/"))
time.sleep(2)
driver.save_screenshot(f"{SCR}/09_test_report.png")
shots.append("09_test_report.png")
print("9/9 Test report captured")

driver.quit()
print("\nAll screenshots saved:")
for s in shots:
    print(f"  - {SCR}/{s}")

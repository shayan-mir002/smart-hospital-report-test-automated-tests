"""
take_screenshots.py - Capture Phase 7 screenshots
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

BASE = "http://localhost:5000"
SCR = "screenshots"
os.makedirs(SCR, exist_ok=True)

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(options=options)

# 1. Login page
driver.get(f"{BASE}/login")
time.sleep(1)
driver.save_screenshot(f"{SCR}/fig1_login_page.png")
print("1/8 Login page")

# 2. Admin dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").send_keys("admin")
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/fig2_admin_dashboard.png")
print("2/8 Admin dashboard")

# 3. Doctor dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("doctor")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/fig3_doctor_dashboard.png")
print("3/8 Doctor dashboard")

# 4. Patient dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("patient")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/fig4_patient_dashboard.png")
print("4/8 Patient dashboard")

# 5. Lab dashboard
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("labtech")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("password")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/fig5_lab_dashboard.png")
print("5/8 Lab dashboard")

# 6. Lab pending tests
driver.get(f"{BASE}/lab/pending")
time.sleep(2)
driver.save_screenshot(f"{SCR}/fig6_lab_pending_tests.png")
print("6/8 Lab pending tests")

# 7. Invalid login
driver.get(f"{BASE}/login")
driver.find_element(By.NAME, "username").clear()
driver.find_element(By.NAME, "username").send_keys("admin")
driver.find_element(By.NAME, "password").clear()
driver.find_element(By.NAME, "password").send_keys("wrongpassword")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)
driver.save_screenshot(f"{SCR}/fig7_invalid_login.png")
print("7/8 Invalid login")

# 8. Test suite HTML report
driver.get("file:///" + os.path.abspath(f"{SCR}/../reports/phase7_suite_report_20260618_190736.html").replace("\\", "/"))
time.sleep(2)
driver.save_screenshot(f"{SCR}/fig8_suite_report.png")
print("8/8 Suite report")

driver.quit()
print("\nDone - 8 screenshots saved")

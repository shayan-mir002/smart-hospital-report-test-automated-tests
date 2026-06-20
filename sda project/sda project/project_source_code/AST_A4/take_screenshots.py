"""
SHRTMS - Screenshot Capture Script (v4)
Direct navigation and robust flow handling
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "http://127.0.0.1:5000"
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

def take_screenshot(driver, filename):
    filepath = os.path.join(OUTPUT_DIR, filename)
    driver.save_screenshot(filepath)
    print(f"  [OK] Saved: {filename}")
    return filepath

def js_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({behavior: 'instant', block: 'center'});", element)
    time.sleep(0.3)
    driver.execute_script("arguments[0].click();", element)

def type_text(driver, by, value, text):
    el = WebDriverWait(driver, 10).until(EC.presence_of_element_located((by, value)))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
    time.sleep(0.2)
    el.clear()
    el.send_keys(text)
    return el

def login(driver, username, password):
    driver.get(f"{BASE_URL}/login")
    time.sleep(1)
    type_text(driver, By.NAME, "username", username)
    type_text(driver, By.NAME, "password", password)
    js_click(driver, driver.find_element(By.CSS_SELECTOR, "button[type='submit']"))
    time.sleep(2)

def main():
    print("=" * 60)
    print("SHRTMS - Screenshot Capture v4")
    print("=" * 60)

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(options=options)

    try:
        # ============================================================
        # Figure 1 - Login Page
        # ============================================================
        print("\n[1] Login Page...")
        driver.get(f"{BASE_URL}/login")
        time.sleep(2)
        take_screenshot(driver, "Figure1_Login.png")

        # ============================================================
        # Figure 2 - Dashboard (Doctor)
        # ============================================================
        print("\n[2] Dashboard...")
        login(driver, "doctor", "password")
        driver.get(f"{BASE_URL}/doctor")
        time.sleep(2)
        take_screenshot(driver, "Figure2_Dashboard.png")

        # ============================================================
        # Figure 3 - Patient Search
        # ============================================================
        print("\n[3] Patient Search...")
        driver.get(f"{BASE_URL}/doctor?search_query=patient")
        time.sleep(2)
        take_screenshot(driver, "Figure3_PatientSearch.png")

        # ============================================================
        # Figure 4 - Create Test Request
        # ============================================================
        print("\n[4] Create Test Request...")
        type_text(driver, By.NAME, "diagnosis", "Routine checkup - CBC required")
        type_text(driver, By.NAME, "treatment_notes", "Patient needs complete blood count analysis")
        try:
            sel = driver.find_element(By.NAME, "test_type_ids")
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", sel)
            time.sleep(0.3)
            opts = sel.find_elements(By.TAG_NAME, "option")
            if opts:
                driver.execute_script("arguments[0].selected = true; arguments[0].dispatchEvent(new Event('change'));", opts[0])
        except Exception as e:
            print(f"  [!] Test select: {e}")
        take_screenshot(driver, "Figure4_CreateTestRequest.png")

        # ============================================================
        # Figure 5 - Submit
        # ============================================================
        print("\n[5] Confirmation...")
        try:
            btns = driver.find_elements(By.XPATH, "//button[contains(text(), 'Create') or contains(text(), 'Prescribe')]")
            if btns:
                js_click(driver, btns[0])
                time.sleep(2)
        except Exception as e:
            print(f"  [!] Submit: {e}")
        take_screenshot(driver, "Figure5_RequestCreated.png")

        # ============================================================
        # Figure 6 - Report View
        # ============================================================
        print("\n[6] Report View...")

        # Log in as patient, pay for any pending test
        login(driver, "patient", "password")
        driver.get(f"{BASE_URL}/dashboard")
        time.sleep(2)

        try:
            pay_btns = driver.find_elements(By.XPATH, "//button[contains(text(), 'Pay Now')]")
            if pay_btns:
                js_click(driver, pay_btns[0])
                time.sleep(1)
                radio_btns = driver.find_elements(By.CSS_SELECTOR, "input[name='payment_method']")
                if radio_btns:
                    js_click(driver, radio_btns[0])
                    time.sleep(0.5)
                    confirm_btns = driver.find_elements(By.XPATH, "//button[contains(text(), 'Confirm')]")
                    if confirm_btns:
                        js_click(driver, confirm_btns[0])
                        time.sleep(2)
                        print("  [i] Payment completed")
        except Exception as e:
            print(f"  [!] Payment: {e}")

        # Log in as labtech
        login(driver, "labtech", "password")

        # Try to assign and process a test
        driver.get(f"{BASE_URL}/lab/pending")
        time.sleep(2)

        test_assigned = False
        try:
            lab_selects = driver.find_elements(By.NAME, "laboratory_id")
            if lab_selects:
                Select(lab_selects[0]).select_by_index(1)
                time.sleep(0.3)
                assign_btns = driver.find_elements(By.XPATH, "//button[contains(text(), 'Assign')]")
                if assign_btns:
                    js_click(driver, assign_btns[0])
                    time.sleep(2)
                    test_assigned = True
                    print("  [i] Test assigned to lab")
        except Exception as e:
            print(f"  [!] Lab assign: {e}")

        # Enter results
        driver.get(f"{BASE_URL}/lab/processing")
        time.sleep(2)

        try:
            result_links = driver.find_elements(By.XPATH, "//a[contains(text(), 'Enter Results')]")
            if result_links:
                js_click(driver, result_links[0])
                time.sleep(2)
                type_text(driver, By.NAME, "result",
                    "CBC Results:\n- Hemoglobin: 14.2 g/dL (Normal)\n- RBC Count: 5.1 million/uL (Normal)\n- WBC Count: 7,500/uL (Normal)\n- Platelets: 250,000/uL (Normal)")
                type_text(driver, By.NAME, "remarks", "All parameters normal.")
                submit_btns = driver.find_elements(By.CSS_SELECTOR, "button[type='submit']")
                if submit_btns:
                    js_click(driver, submit_btns[0])
                    time.sleep(2)
                    print("  [i] Test results entered")
        except Exception as e:
            print(f"  [!] Result entry: {e}")

        # Now navigate to a report - try direct URL for completed test
        # The lab dashboard shows completed tests with IDs
        driver.get(f"{BASE_URL}/lab/test_history")
        time.sleep(2)
        page_text = driver.find_element(By.TAG_NAME, "body").text

        # Try clicking a View Report link
        report_clicked = False
        for link_text in ["View Report", "View"]:
            try:
                links = driver.find_elements(By.XPATH, f"//a[contains(text(), '{link_text}')]")
                if links:
                    js_click(driver, links[0])
                    time.sleep(2)
                    report_clicked = True
                    print(f"  [i] Clicked '{link_text}' link")
                    break
            except Exception as e:
                print(f"  [!] '{link_text}' link: {e}")

        # If no lab report, try patient report route
        if not report_clicked:
            print("  [i] Trying patient dashboard report...")
            login(driver, "patient", "password")
            driver.get(f"{BASE_URL}/dashboard")
            time.sleep(2)
            try:
                view_btns = driver.find_elements(By.XPATH, "//a[contains(text(), 'View Report')]")
                if view_btns:
                    js_click(driver, view_btns[0])
                    time.sleep(2)
            except Exception as e:
                print(f"  [!] Patient report: {e}")

        take_screenshot(driver, "Figure6_ReportView.png")

        # ============================================================
        # Figure 7 - Billing
        # ============================================================
        print("\n[7] Billing...")
        login(driver, "patient", "password")
        driver.get(f"{BASE_URL}/dashboard")
        time.sleep(2)
        take_screenshot(driver, "Figure7_Billing.png")

        # ============================================================
        # Figure 8 - Logout
        # ============================================================
        print("\n[8] Logout...")
        driver.get(f"{BASE_URL}/logout")
        time.sleep(2)
        driver.get(f"{BASE_URL}/login")
        time.sleep(2)
        take_screenshot(driver, "Figure8_Logout.png")

        print("\n" + "=" * 60)
        print("All 8 screenshots captured!")
        print("=" * 60)

    except Exception as e:
        print(f"\n  [Error] {e}")
        import traceback
        traceback.print_exc()
        take_screenshot(driver, "Error_Screenshot.png")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()

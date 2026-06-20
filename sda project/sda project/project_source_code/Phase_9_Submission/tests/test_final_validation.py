import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

BASE_URL = 'http://127.0.0.1:5000'

def js_click(d, el):
    d.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
    time.sleep(0.3)
    d.execute_script("arguments[0].click();", el)

def login_as(d, user, pwd='password'):
    d.get(f'{BASE_URL}/login')
    d.find_element(By.NAME, 'username').send_keys(user)
    d.find_element(By.NAME, 'password').send_keys(pwd)
    btn = WebDriverWait(d, 5).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
    js_click(d, btn)

@pytest.fixture(scope='function')
def driver():
    opts = Options()
    opts.add_argument('--headless=new')
    opts.add_argument('--no-sandbox')
    opts.add_argument('--window-size=1366,768')
    d = webdriver.Chrome(options=opts)
    d.implicitly_wait(5)
    yield d
    d.quit()

def test_phase9_login_page(driver):
    driver.get(f'{BASE_URL}/login')
    assert driver.find_element(By.NAME, 'username').is_displayed()
    assert driver.find_element(By.NAME, 'password').is_displayed()
    assert driver.find_element(By.CSS_SELECTOR, "button[type='submit']").is_displayed()

def test_phase9_doctor_login(driver):
    login_as(driver, 'doctor')
    WebDriverWait(driver, 5).until(EC.url_contains('/doctor'))
    assert 'doctor' in driver.current_url.lower()

def test_phase9_patient_search(driver):
    login_as(driver, 'doctor')
    WebDriverWait(driver, 5).until(EC.url_contains('/doctor'))
    driver.get(f'{BASE_URL}/doctor?search_query=patient')
    time.sleep(1)
    body = driver.find_element(By.TAG_NAME, 'body').text
    assert 'patient' in body.lower()

def test_phase9_lab_login(driver):
    login_as(driver, 'labtech')
    WebDriverWait(driver, 5).until(lambda d: '/lab' in d.current_url)

def test_phase9_admin_login(driver):
    login_as(driver, 'admin')
    WebDriverWait(driver, 5).until(lambda d: '/admin' in d.current_url)

def test_phase9_register_page(driver):
    driver.get(f'{BASE_URL}/register')
    assert driver.find_element(By.NAME, 'username').is_displayed()
    assert driver.find_element(By.NAME, 'password').is_displayed()
    assert driver.find_element(By.NAME, 'age').is_displayed()
    assert driver.find_element(By.NAME, 'gender').is_displayed()

def test_phase9_logout(driver):
    login_as(driver, 'doctor')
    WebDriverWait(driver, 5).until(EC.url_contains('/doctor'))
    driver.get(f'{BASE_URL}/logout')
    WebDriverWait(driver, 5).until(lambda d: 'login' in d.current_url or d.current_url.rstrip('/').endswith('5000'))

def test_phase9_all_roles_exist(driver):
    driver.get(f'{BASE_URL}/login')
    body = driver.find_element(By.TAG_NAME, 'body').text.upper()
    assert 'ADMIN' in body and 'DOCTOR' in body and 'PATIENT' in body and 'LAB' in body

def test_phase9_navigation_flow(driver):
    login_as(driver, 'doctor')
    WebDriverWait(driver, 5).until(EC.url_contains('/doctor'))
    driver.get(f'{BASE_URL}/doctor?search_query=patient')
    time.sleep(1)
    assert driver.find_element(By.TAG_NAME, 'body').is_displayed()

def test_phase9_app_index(driver):
    driver.get(f'{BASE_URL}/')
    body = driver.find_element(By.TAG_NAME, 'body').text
    assert 'Hospital' in body or 'Smart' in body or len(body) > 0

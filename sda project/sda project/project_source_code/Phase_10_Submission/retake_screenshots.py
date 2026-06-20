import os, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

BASE = r'C:\Users\Lenovo\Desktop\sda project\sda project\project_source_code'
OUT = os.path.join(BASE, 'Phase_10_Submission', 'docs', 'assets')
os.makedirs(OUT, exist_ok=True)

opts = Options()
opts.add_argument('--headless=new')
opts.add_argument('--no-sandbox')
opts.add_argument('--window-size=1366,900')
d = webdriver.Chrome(options=opts)
wait = WebDriverWait(d, 8)

def ss(name):
    path = os.path.join(OUT, name)
    d.save_screenshot(path)
    size = os.path.getsize(path)
    print(f'  {name} ({size/1024:.0f}KB)')
    return name

try:
    print('Re-taking screenshots...')

    d.get('http://127.0.0.1:5000/login')
    time.sleep(2)
    ss('fig1_login_page.png')

    d.get('http://127.0.0.1:5000/login')
    d.find_element(By.NAME, 'username').send_keys('admin')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(3)
    wait.until(lambda x: '/admin' in x.current_url or '/dashboard' in x.current_url)
    ss('fig2_admin_dashboard.png')

    d.get('http://127.0.0.1:5000/logout')
    d.get('http://127.0.0.1:5000/login')
    d.find_element(By.NAME, 'username').send_keys('doctor')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(3)
    wait.until(lambda x: '/doctor' in x.current_url)
    ss('fig3_doctor_dashboard.png')

    d.get('http://127.0.0.1:5000/logout')
    d.get('http://127.0.0.1:5000/login')
    d.find_element(By.NAME, 'username').send_keys('patient')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(4)
    ss('fig4_patient_dashboard.png')

    d.get('http://127.0.0.1:5000/logout')
    time.sleep(1)
    d.get('http://127.0.0.1:5000/login')
    d.find_element(By.NAME, 'username').send_keys('labtech')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(4)
    ss('fig5_lab_dashboard.png')

    d.get('http://127.0.0.1:5000/lab/pending')
    time.sleep(3)
    ss('fig6_lab_pending_tests.png')

    d.get('http://127.0.0.1:5000/register')
    time.sleep(2)
    ss('fig7_register_page.png')

    d.get('http://127.0.0.1:5000/logout')
    time.sleep(1)
    d.get('http://127.0.0.1:5000/login')
    d.find_element(By.NAME, 'username').send_keys('invalid')
    d.find_element(By.NAME, 'password').send_keys('wrong')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(3)
    ss('fig8_invalid_login.png')

    d.get('http://127.0.0.1:5000/lab/test_history')
    time.sleep(3)
    ss('fig9_test_history.png')

    d.get('http://127.0.0.1:5000/')
    time.sleep(2)
    ss('fig10_index_page.png')

    print(f'\n✅ All screenshots saved to: {OUT}')

finally:
    d.quit()

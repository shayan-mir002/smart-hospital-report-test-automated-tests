import os, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

BASE = r'C:\Users\Lenovo\Desktop\sda project\sda project\project_source_code'
OUT = os.path.join(BASE, 'Phase_9_Submission', 'docs', 'assets')
os.makedirs(OUT, exist_ok=True)

opts = Options()
opts.add_argument('--headless=new')
opts.add_argument('--no-sandbox')
opts.add_argument('--window-size=1366,768')
d = webdriver.Chrome(options=opts)

def ss(name):
    path = os.path.join(OUT, name)
    d.save_screenshot(path)
    print(f'  Saved: {name}')
    return name

try:
    print('Taking screenshots...')

    d.get('http://127.0.0.1:5000/login')
    time.sleep(2)
    ss('fig1_login_page.png')

    d.get('http://127.0.0.1:5000/login')
    d.find_element(By.NAME, 'username').send_keys('admin')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(2)
    ss('fig2_admin_dashboard.png')

    d.get('http://127.0.0.1:5000/logout')
    d.get('http://127.0.0.1:5000/login')
    time.sleep(1)
    d.find_element(By.NAME, 'username').send_keys('doctor')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(2)
    ss('fig3_doctor_dashboard.png')

    d.get('http://127.0.0.1:5000/logout')
    d.get('http://127.0.0.1:5000/login')
    time.sleep(1)
    d.find_element(By.NAME, 'username').send_keys('patient')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(2)
    ss('fig4_patient_dashboard.png')

    d.get('http://127.0.0.1:5000/logout')
    d.get('http://127.0.0.1:5000/login')
    time.sleep(1)
    d.find_element(By.NAME, 'username').send_keys('labtech')
    d.find_element(By.NAME, 'password').send_keys('password')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(2)
    ss('fig5_lab_dashboard.png')

    d.get('http://127.0.0.1:5000/lab/pending')
    time.sleep(2)
    ss('fig6_lab_pending_tests.png')

    d.get('http://127.0.0.1:5000/register')
    time.sleep(2)
    ss('fig7_register_page.png')

    d.get('http://127.0.0.1:5000/login')
    time.sleep(1)
    d.find_element(By.NAME, 'username').send_keys('invalid')
    d.find_element(By.NAME, 'password').send_keys('wrong')
    d.execute_script("document.querySelector('button[type=\"submit\"]').click()")
    time.sleep(2)
    ss('fig8_invalid_login.png')

    d.get('http://127.0.0.1:5000/lab/test_history')
    time.sleep(2)
    ss('fig9_test_history.png')

    d.get('http://127.0.0.1:5000/')
    time.sleep(2)
    ss('fig10_index_page.png')

    print(f'\nAll screenshots saved to: {OUT}')

finally:
    d.quit()

import os, time
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

OUTPUT_DIR = r'C:\Users\Lenovo\Desktop\sda project\sda project\project_source_code\AST_A4'
XPI_PATH = r'C:\Users\Lenovo\Downloads\selenium_ide-3.17.4.xpi'

print('Starting Firefox with Selenium IDE...')
o = Options()
o.add_argument('--width=1400')
o.add_argument('--height=900')
d = webdriver.Firefox(options=o)
wait = WebDriverWait(d, 15)

try:
    print('[1] Installing addon...')
    addon_id = d.install_addon(XPI_PATH, temporary=True)
    print(f'  Addon ID: {addon_id}')
    time.sleep(3)

    print('[2] Opening about:debugging to verify addon...')
    d.get('about:debugging#/runtime/this-firefox')
    time.sleep(5)
    d.save_screenshot(os.path.join(OUTPUT_DIR, '_ide_debug.png'))
    body_text = d.find_element(By.TAG_NAME, 'body').text[:1000]
    print(f'  Debug page body: {body_text[:300]}')

    if 'selenium' in body_text.lower() or 'Selenium' in body_text or addon_id in body_text:
        print('  Addon confirmed visible in about:debugging!')

    print('[3] Trying extension page...')
    for ext_path in ['index.html', 'popup.html', 'popup/index.html']:
        url = f'moz-extension://{addon_id}/{ext_path}'
        print(f'  Trying: {url}')
        try:
            d.get(url)
            time.sleep(5)
            body = d.find_element(By.TAG_NAME, 'body').text[:500]
            print(f'  Body: {body[:200]}')
            if body.strip():
                print(f'  SUCCESS: {ext_path} loaded!')
                d.save_screenshot(os.path.join(OUTPUT_DIR, f'_ide_{ext_path.replace("/","_")}.png'))
                break
        except Exception as e2:
            print(f'  Failed: {e2}')

    print('[4] Trying selenium IDE project file directly via webdriver...')
    d.get('http://127.0.0.1:5000/login')
    wait.until(EC.presence_of_element_located((By.NAME, "username")))
    d.save_screenshot(os.path.join(OUTPUT_DIR, '_app_login.png'))
    print('  App login page loaded OK')

except Exception as e:
    print(f'ERROR: {e}')
    import traceback
    traceback.print_exc()
finally:
    try: d.quit()
    except: pass

print('Done')

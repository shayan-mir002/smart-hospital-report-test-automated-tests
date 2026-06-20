import os, time, subprocess
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

OUTPUT_DIR = r'C:\Users\Lenovo\Desktop\sda project\sda project\project_source_code\AST_A4'
XPI_PATH = r'C:\Users\Lenovo\Downloads\selenium_ide-3.17.4.xpi'
SIDE_PATH = r'C:\Users\Lenovo\Desktop\sda project\sda project\project_source_code\AST_A4\shrtms_selenium_ide.side'

print('Starting Firefox IDE diagnostic...')
o = Options()
o.add_argument('--width=1400')
o.add_argument('--height=900')
d = webdriver.Firefox(options=o)

try:
    print('[0] Firefox version check...')
    d.get('about:support')
    time.sleep(3)
    page = d.find_element(By.TAG_NAME, 'body').text
    for line in page.split('\n'):
        if 'Firefox' in line and 'Version' in line:
            print(f'  {line.strip()}')
        if 'Application ID' in line:
            print(f'  {line.strip()}')
    d.save_screenshot(os.path.join(OUTPUT_DIR, '_ff_aboutsupport.png'))

    print('[1] Testing blank page screenshot...')
    d.get('about:blank')
    time.sleep(2)
    d.save_screenshot(os.path.join(OUTPUT_DIR, '_ff_blank.png'))
    print('  Blank page OK')

    print('[2] Installing addon...')
    addon_id = d.install_addon(XPI_PATH, temporary=True)
    print(f'  Addon ID: {addon_id}')
    time.sleep(3)
    d.save_screenshot(os.path.join(OUTPUT_DIR, '_ff_after_install.png'))

    print('[3] Checking about:debugging...')
    d.get('about:debugging#/runtime/this-firefox')
    time.sleep(5)
    d.save_screenshot(os.path.join(OUTPUT_DIR, '_ff_debugging.png'))
    page_text = d.find_element(By.TAG_NAME, 'body').text[:2000]
    print(f'  Debug page text: {page_text[:500]}')

    print('[4] Trying to navigate to extension...')
    for ext_path in ['index.html', 'popup.html', 'popup/index.html']:
        url = f'moz-extension://{addon_id}/{ext_path}'
        print(f'  URL: {url}')
        try:
            d.get(url)
            time.sleep(8)
            body = d.find_element(By.TAG_NAME, 'body').text[:500]
            print(f'  Body: {body[:200]}')
            if body.strip():
                print(f'  EXTENSION LOADED via {ext_path}!')
                d.save_screenshot(os.path.join(OUTPUT_DIR, f'_ff_ext_{ext_path.replace("/","_")}.png'))
                break
        except Exception as e:
            print(f'  FAILED: {e}')

    print('[5] Trying selenium-side-runner approach...')
    runner_path = os.path.expanduser(r'~\AppData\Roaming\npm\selenium-side-runner.cmd')
    if os.path.exists(runner_path):
        print(f'  selenium-side-runner found at {runner_path}')
        print('  You can run: selenium-side-runner "shrtms_selenium_ide.side"')
    else:
        node_path = os.path.expanduser(r'~\AppData\Roaming\npm\selenium-side-runner.cmd')
        local_node = r'node_modules\.bin\selenium-side-runner.cmd'
        if os.path.exists(local_node):
            print(f'  Local selenium-side-runner found: {local_node}')
        else:
            print('  selenium-side-runner not installed.')
            print('  Install: npm install -g selenium-side-runner')
            print('  Then run: selenium-side-runner "shrtms_selenium_ide.side"')

    print('[6] Verifying app is reachable...')
    try:
        d.get('http://127.0.0.1:5000/login')
        wait = WebDriverWait(d, 5)
        wait.until(EC.presence_of_element_located((By.NAME, "username")))
        print('  App login page accessible!')
        d.save_screenshot(os.path.join(OUTPUT_DIR, '_ff_app_login.png'))
    except Exception as e:
        print(f'  App not reachable: {e}')

except Exception as e:
    print(f'ERROR: {e}')
    import traceback
    traceback.print_exc()
    try: d.save_screenshot(os.path.join(OUTPUT_DIR, '_ff_error.png'))
    except: pass
finally:
    try: d.quit()
    except: pass

print('Done')

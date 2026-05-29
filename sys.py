
"""
alirezaahmadi.ara.1999@gmail.com
## 14050226 | Saturday

--> Just try to keep connecting <--

"""
## enter your username and passwork in order inside, for example "4041220004"
YOUR_USERNAME = ""
YOUR_PASSWORD = ""
# enter your loging page address from web
loging_url = ""

mode = 1

if mode == 0:
    mode0 = True
    mode1 = False
elif mode == 1:
    mode1 = True
    mode0 = False
else:
    print("wrog thing happen in settings")

system = 1


if system == 0:
    import logging

    # Logging setup
    logging.basicConfig(
        filename=r"C:\SeleniumDrivers\internet_auto_login.log",  # Change path if needed
        level=logging.INFO,
        format="%(asctime)s - %(message)s",
    )

    def log(msg):
        logging.info(msg)



    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys
    import time
    import schedule
    import subprocess

    # Your credentials and paths
    
    USERNAME = YOUR_USERNAME
    
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    CHROMEDRIVER_PATH = r"C:\SeleniumDrivers\chromedriver.exe"  # Change this
    ANYDESK_PATH = r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe"  # Change if needed

    def login_and_launch():
        log("Starting login process...")

        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        from selenium.webdriver.chrome.service import Service
        service = Service(CHROMEDRIVER_PATH)
        driver = webdriver.Chrome(service=service, options=options)

        try:
            driver.get(LOGIN_URL)
            time.sleep(3)

            username_field = driver.find_element(By.NAME, "username")
            password_field = driver.find_element(By.NAME, "password")

            username_field.send_keys(USERNAME)
            password_field.send_keys(PASSWORD)

            # Find the login button and click it
            login_button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
            login_button.click()

            log("Login submitted.")
            time.sleep(5)  # wait for login process

        except Exception as e:
            log("Error during login:", e)

        finally:
            driver.quit()

        # Launch AnyDesk
        try:
            subprocess.Popen([ANYDESK_PATH])
            #subprocess.Popen(f'"{ANYDESK_PATH}"', shell=True)
            log("AnyDesk launched.")
        except Exception as e:
            log("Error launching AnyDesk:", e)
            #log(f"Error launching AnyDesk: {e}")

        log("Cycle complete.\n")

    # Run immediately
    login_and_launch()

    # Schedule every 2 hours
    schedule.every(2).hours.do(login_and_launch)

    log("Scheduler running. Press Ctrl+C to stop.")
    while True:
        schedule.run_pending()
        time.sleep(10)


    import logging
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    import time
    import schedule
    import subprocess


    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager

    # This automatically finds the right ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)


    # Logging setup
    logging.basicConfig(
        filename=r"C:\SeleniumDrivers\internet_auto_login.log",
        level=logging.INFO,
        format="%(asctime)s - %(message)s",
    )

    def log(msg):
        logging.info(msg)

    # Credentials and paths
    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    CHROMEDRIVER_PATH = r"C:\SeleniumDrivers\chromedriver.exe"
    ANYDESK_PATH = r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe"

    def login_and_launch():
        log("Starting login process...")

        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        from selenium.webdriver.chrome.service import Service
        service = Service(CHROMEDRIVER_PATH)
        driver = webdriver.Chrome(service=service, options=options)

        try:
            driver.get(LOGIN_URL)
            time.sleep(3)

            username_field = driver.find_element(By.NAME, "username")
            password_field = driver.find_element(By.NAME, "password")

            username_field.send_keys(USERNAME)
            password_field.send_keys(PASSWORD)

            # Find the login button and click it
            login_button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
            login_button.click()

            log("Login submitted.")
            time.sleep(5)  # wait for login process

        except Exception as e:
            log(f"Error during login: {e}")

        finally:
            driver.quit()

        # --- FIXED ANYDESK LAUNCH SECTION ---
        try:
            log("Attempting to launch AnyDesk...")
            # Use Windows 'start' command (most reliable)
            subprocess.Popen(f'start "" "{ANYDESK_PATH}"', shell=True)
            log("AnyDesk launch command executed.")
        except Exception as e:
            log(f"Error launching AnyDesk: {e}")

        log("Cycle complete.\n")

    # Run immediately
    login_and_launch()

    # Schedule every 2 hours
    schedule.every(2).hours.do(login_and_launch)

    log("Scheduler running. Press Ctrl+C to stop.")
    while True:
        schedule.run_pending()
        time.sleep(10)

    import asyncio
    import subprocess

    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    #ANYDESK_PATH = r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe"
    ANYDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"

    async def login():
        import nodriver as nd
        
        browser = await nd.start()
        page = await browser.get(LOGIN_URL)
        
        # Fill username and password
        username_field = await page.select('input[name="username"]')
        password_field = await page.select('input[name="password"]')
        
        await username_field.send_keys(USERNAME)
        await password_field.send_keys(PASSWORD)
        
        # Click login button
        login_button = await page.select('button[type="submit"]')
        await login_button.click()
        
        await asyncio.sleep(5)
        await browser.stop()

    def login_and_launch():
        asyncio.run(login())
        
        # Launch AnyDesk
        try:
            subprocess.Popen(f'start "" "{ANYDESK_PATH}"', shell=True)
            print("AnyDesk launched")
        except Exception as e:
            print(f"Error: {e}")

    if __name__ == "__main__":
        login_and_launch()




if system == 0:
    import asyncio
    import subprocess
    import os

    LOGIN_URL = loging_url

    # Fix the path - note the backslash between RustDesk and rustdesk.exe
    RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"

    # Alternative common paths (uncomment if needed):
    # RUSTDESK_PATH = r"C:\Program Files (x86)\RustDesk\rustdesk.exe"
    # RUSTDESK_PATH = r"C:\Users\image-lab\AppData\Local\Programs\RustDesk\rustdesk.exe"

    async def login():
        import nodriver as nd
        
        browser = await nd.start()
        page = await browser.get(LOGIN_URL)
        
        # Fill username and password
        username_field = await page.select('input[name="username"]')
        password_field = await page.select('input[name="password"]')
        
        await username_field.send_keys(USERNAME)
        await password_field.send_keys(PASSWORD)
        
        # Click login button
        login_button = await page.select('button[type="submit"]')
        await login_button.click()
        
        await asyncio.sleep(5)
        await browser.stop()

    def login_and_launch():
        asyncio.run(login())
        
        # Check if file exists before launching
        if not os.path.exists(RUSTDESK_PATH):
            print(f"ERROR: RustDesk not found at {RUSTDESK_PATH}")
            print("Please check the installation path")
            return
        
        # Launch RustDesk
        try:
            subprocess.Popen(f'start "" "{RUSTDESK_PATH}"', shell=True)
            print("RustDesk launched successfully")
        except Exception as e:
            print(f"Error launching RustDesk: {e}")

    if __name__ == "__main__":
        login_and_launch()
        
        
        
        
if system == 0:        
    import asyncio
    import subprocess
    import os

    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"

    async def wait_for_element(page, selector, timeout=10):
        """Wait for an element to appear on the page"""
        start_time = asyncio.get_event_loop().time()
        while asyncio.get_event_loop().time() - start_time < timeout:
            try:
                element = await page.query_selector(selector)
                if element:
                    return element
            except:
                pass
            await asyncio.sleep(0.5)
        return None

    async def login():
        import nodriver as nd
        
        # Start browser with options
        browser = await nd.start(
            headless=False,  # Set to False so you can see what's happening
            sandbox=False
        )
        
        page = await browser.get(LOGIN_URL)
        
        # Important: Wait for the page to fully load
        await page.wait_for("body", timeout=30)
        
        # Additional wait for any JavaScript
        await asyncio.sleep(3)
        
        print("Looking for login form...")
        
        # Try to find username field with patience
        username_field = await wait_for_element(page, 'input[name="username"]', timeout=10)
        
        if not username_field:
            # Try alternative common names
            for name in ['user', 'email', 'login', 'uid']:
                username_field = await wait_for_element(page, f'input[name="{name}"]', timeout=3)
                if username_field:
                    print(f"Found username field with name='{name}'")
                    break
        
        # Try to find password field
        password_field = await wait_for_element(page, 'input[name="password"]', timeout=10)
        
        if not password_field:
            password_field = await wait_for_element(page, 'input[type="password"]', timeout=5)
        
        if username_field and password_field:
            print("Found both fields, entering credentials...")
            await username_field.send_keys(USERNAME)
            await password_field.send_keys(PASSWORD)
            
            # Wait a moment before clicking
            await asyncio.sleep(1)
            
            # Look for submit button
            submit_button = await wait_for_element(page, 'button[type="submit"]', timeout=5)
            if not submit_button:
                submit_button = await wait_for_element(page, 'input[type="submit"]', timeout=5)
            
            if submit_button:
                await submit_button.click()
                print("Login submitted")
            else:
                print("No submit button found, pressing Enter")
                await password_field.send_keys('\n')
            
            # Wait for login to process
            await asyncio.sleep(5)
        else:
            print("Could not find login form elements")
            print("Username field found:", username_field is not None)
            print("Password field found:", password_field is not None)
        
        await asyncio.sleep(2)
        await browser.stop()

    def login_and_launch():
        asyncio.run(login())
        
        if os.path.exists(RUSTDESK_PATH):
            subprocess.Popen(f'start "" "{RUSTDESK_PATH}"', shell=True)
            print("RustDesk launched")
        else:
            print(f"RustDesk not found")

    if __name__ == "__main__":
        login_and_launch()
    
    
    
if system == 0:    
    import asyncio
    import subprocess
    import os

    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    LOGOUT_URL = loging_url  # Try common logout URLs
    RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"

    async def login():
        import nodriver as nd
        
        browser = await nd.start(headless=False)
        
        # Try to logout first (clear any existing session)
        print("Clearing existing session...")
        try:
            logout_page = await browser.get(LOGOUT_URL)
            await asyncio.sleep(2)
        except:
            print("No logout endpoint found - continuing")
        
        # Now go to login page
        page = await browser.get(LOGIN_URL)
        await asyncio.sleep(3)
        
        # Look for login form
        username_field = await page.select('input[name="username"]')
        password_field = await page.select('input[name="password"]')
        
        if username_field and password_field:
            print("Login form found - entering credentials...")
            await username_field.send_keys(USERNAME)
            await password_field.send_keys(PASSWORD)
            
            login_button = await page.select('button[type="submit"]')
            if login_button:
                await login_button.click()
                print("Login submitted")
                await asyncio.sleep(5)
            else:
                await password_field.send_keys('\n')
                print("Enter key pressed")
        else:
            print("Still no login form - might already be connected")
        
        await browser.stop()

    def login_and_launch():
        asyncio.run(login())
        
        if os.path.exists(RUSTDESK_PATH):
            subprocess.Popen(f'start "" "{RUSTDESK_PATH}"', shell=True)
            print("RustDesk launched")

    if __name__ == "__main__":
        login_and_launch()
    
    
    
    
if system == 0:    
    import asyncio
    import subprocess
    import os
    import socket
    import sys
    import logging
    from datetime import datetime

    Setup logging
    LOG_FILE = r"C:\SeleniumDrivers\auto_login.log"
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"

    def is_connected():
        """Check internet connectivity"""
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=5)
            return True
        except OSError:
            return False

    async def login_with_nodriver():
        """Login using nodriver - requires user session"""
        try:
            import nodriver as nd
            
            Launch browser
            browser = await nd.start(headless=False)  # Must NOT be headless for captive portals
            page = await browser.get(LOGIN_URL)
            await asyncio.sleep(5)
            
           Login logic
            username_field = await page.select('input[name="username"]')
            password_field = await page.select('input[name="password"]')
            
            if username_field and password_field:
                await username_field.send_keys(USERNAME)
                await password_field.send_keys(PASSWORD)
                
                login_button = await page.select('button[type="submit"]')
                if login_button:
                    await login_button.click()
                
                await asyncio.sleep(5)
                logging.info("Login attempted")
            
            await browser.stop()
            return True
            
        except Exception as e:
            logging.error(f"Nodriver login failed: {e}")
            return False

    def login_with_requests_fallback():
        """Fallback using requests if possible"""
        try:
            import requests
            
            Try to detect if this is a simple POST login
            session = requests.Session()
            payload = {
                'username': USERNAME,
                'password': PASSWORD
            }
            
            # This might not work - depends on your university's system
            response = session.post(LOGIN_URL, data=payload, timeout=10)
            
            if response.status_code == 200:
                logging.info("Requests login attempted")
                return True
            
        except Exception as e:
            logging.error(f"Requests fallback failed: {e}")
        
        return False

    def login_and_launch():
        """Main function with fallbacks"""
        
        Check if already connected
        if is_connected():
            logging.info("Already connected - no login needed")
        else:
            logging.info("No internet - attempting login")
            
            Try nodriver first (needs user session)
            success = asyncio.run(login_with_nodriver())
            
            if not success:
                Try requests fallback
                success = login_with_requests_fallback()
            
            if success:
                logging.info("Login successful")
                Wait a bit for connection to establish
                time.sleep(10)
            else:
                logging.error("All login methods failed")
        
        Launch RustDesk
        if os.path.exists(RUSTDESK_PATH):
            try:
                subprocess.Popen(f'start "" "{RUSTDESK_PATH}"', shell=True)
                logging.info("RustDesk launched")
            except Exception as e:
                logging.error(f"RustDesk error: {e}")

    if __name__ == "__main__":
        login_and_launch()
        
    
    


if system == 0:
    import time
    import subprocess
    import os
    import sys

    # ========== CONFIGURATION ==========
    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"
    # ===================================

    def login_and_launch():
        """Login to university internet and launch RustDesk"""
        
        # Import here to avoid import errors if selenium not installed
        try:
            import undetected_chromedriver as uc
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
        except ImportError:
            print("Installing required packages...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "undetected-chromedriver", "selenium"])
            import undetected_chromedriver as uc
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
        
        driver = None
        try:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Starting login process...")
            
            # Create Chrome options
            options = uc.ChromeOptions()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            # Launch browser (auto-manages ChromeDriver versions)
            driver = uc.Chrome(options=options, headless=False)
            
            # Go to login page
            driver.get(LOGIN_URL)
            time.sleep(3)
            
            # Find and fill username
            username_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
            username_field.clear()
            username_field.send_keys(USERNAME)
            
            # Find and fill password
            password_field = driver.find_element(By.NAME, "password")
            password_field.clear()
            password_field.send_keys(PASSWORD)
            
            # Click login button
            login_button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
            login_button.click()
            
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Login submitted")
            time.sleep(5)
            
        except Exception as e:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Error: {e}")
            
        finally:
            if driver:
                driver.quit()
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Browser closed")
        
        # Launch RustDesk
        if os.path.exists(RUSTDESK_PATH):
            try:
                subprocess.Popen(f'start "" "{RUSTDESK_PATH}"', shell=True)
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] RustDesk launched")
            except Exception as e:
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] RustDesk error: {e}")
        else:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] RustDesk not found")

    if __name__ == "__main__":
        login_and_launch()
        
        


if system == 0:
    import time
    import subprocess
    import os
    import sys

    # ========== CONFIGURATION ==========
    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"
    # ===================================

    def login_and_launch():
        """Login to university internet and launch RustDesk"""
        
        # Import and install packages if needed
        try:
            from selenium import webdriver
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
        except ImportError:
            print("Installing required packages...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "selenium", "webdriver-manager"])
            from selenium import webdriver
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
        
        driver = None
        try:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Starting login process...")
            
            # Auto-download and use correct ChromeDriver
            print("Setting up ChromeDriver (auto-downloading if needed)...")
            service = Service(ChromeDriverManager().install())
            
            # Chrome options
            options = webdriver.ChromeOptions()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--start-maximized')
            
            # Launch browser
            driver = webdriver.Chrome(service=service, options=options)
            print("Browser launched successfully")
            
            # Go to login page
            driver.get(LOGIN_URL)
            time.sleep(3)
            
            # Find and fill username
            username_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
            username_field.clear()
            username_field.send_keys(USERNAME)
            
            # Find and fill password
            password_field = driver.find_element(By.NAME, "password")
            password_field.clear()
            password_field.send_keys(PASSWORD)
            
            # Click login button
            login_button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
            login_button.click()
            
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Login submitted")
            time.sleep(5)
            
        except Exception as e:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Error: {e}")
            
        finally:
            if driver:
                driver.quit()
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Browser closed")
        
        # Launch RustDesk
        if os.path.exists(RUSTDESK_PATH):
            try:
                subprocess.Popen(f'start "" "{RUSTDESK_PATH}"', shell=True)
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] RustDesk launched")
            except Exception as e:
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] RustDesk error: {e}")
        else:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] RustDesk not found at {RUSTDESK_PATH}")

    if __name__ == "__main__":
        login_and_launch()
    
    
    

    
if system == 1:    
    import time
    import subprocess
    import os
    import sys
    import socket

    # ========== CONFIGURATION ==========
    USERNAME = YOUR_USERNAME
    PASSWORD = YOUR_PASSWORD
    LOGIN_URL = loging_url
    RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"
    # ===================================

    def is_connected():
    """Check if we have internet access"""
    try:
        # Try to connect to Google DNS (quick test)
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False

    def login_and_launch():
    """Login to university internet and launch RustDesk"""

    # First check if already connected
    if is_connected():
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Already connected to internet - skipping login")
    else:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] No internet connection - attempting login...")
        
        # Import and install packages if needed
        try:
            from selenium import webdriver
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
        except ImportError:
            print("Installing required packages...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "selenium", "webdriver-manager"])
            from selenium import webdriver
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
        
        driver = None
        try:
            print("Setting up ChromeDriver...")
            service = Service(ChromeDriverManager().install())
            
            options = webdriver.ChromeOptions()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--start-maximized')
            
            driver = webdriver.Chrome(service=service, options=options)
            print("Browser launched")
            
            driver.get(LOGIN_URL)
            time.sleep(3)
            
            username_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
            username_field.clear()
            username_field.send_keys(USERNAME)
            
            password_field = driver.find_element(By.NAME, "password")
            password_field.clear()
            password_field.send_keys(PASSWORD)
            
            login_button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
            login_button.click()
            
            print(f"Login submitted")
            time.sleep(5)
            
        except Exception as e:
            print(f"Login error: {e}")
            
        finally:
            if driver:
                driver.quit()
                print("Browser closed")

    # Launch RustDesk (always launch, whether logged in or not)
    if os.path.exists(RUSTDESK_PATH):
        try:
            subprocess.Popen(f'start "" "{RUSTDESK_PATH}"', shell=True)
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] RustDesk launched")
        except Exception as e:
            print(f"RustDesk error: {e}")
    else:
        print(f"RustDesk not found at {RUSTDESK_PATH}")

    if __name__ == "__main__":
    login_and_launch()

    
    
    
    
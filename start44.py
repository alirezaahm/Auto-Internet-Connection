"""
alirezaahmadi.ara.1999@gamil.com

"""

import time
import subprocess
import os
import requests

# CONFIGURATION

# your pass and user
USERNAME = ""
PASSWORD = ""

# enter the address of logging page
LOGIN_URL = ""

# your path to your remote desktop control
RUSTDESK_PATH = r"C:\Program Files\RustDesk\rustdesk.exe"
ANYDESK_PATH = r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe"

# 


def log(msg):
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}")



# INTERNET CHECK (captive portal aware)

def is_connected():
    try:
        session = requests.Session()

        r = session.get(LOGIN_URL, timeout=5, allow_redirects=True)

        # If still on login page → not authenticated
        if "login" in r.url.lower():
            return False

        return True

    except:
        return False


# LOGIN WITHOUT BROWSER (NO SELENIUM)

def perform_login():
    try:
        session = requests.Session()

        # try to get login page first (important for cookies)
        session.get(LOGIN_URL, timeout=5)

        payload = {
            "username": USERNAME,
            "password": PASSWORD
        }

        response = session.post(LOGIN_URL, data=payload, timeout=5)

        if response.status_code == 200:
            log("Login request sent")

        else:
            log(f"Login response code: {response.status_code}")

    except Exception as e:
        log(f"Login failed: {e}")


# PROCESS CHECK

def is_process_running(name):
    try:
        output = subprocess.check_output(
            "tasklist",
            shell=True,
            text=True
        )
        return name.lower() in output.lower()
    except:
        return False


# START PROGRAM SAFELY

def launch_program(path, process_name, label):

    if not os.path.exists(path):
        log(f"{label} not found")
        return

    if is_process_running(process_name):
        log(f"{label} already running")
        return

    try:
        subprocess.Popen(f'start "" "{path}"', shell=True)
        log(f"{label} launched")

    except Exception as e:
        log(f"{label} error: {e}")


# MAIN LOGIC

def main():

    time.sleep(10)  # allow network to initialize after boot

    if is_connected():
        log("Internet already connected")
    else:
        log("Internet not connected → logging in")
        perform_login()
        time.sleep(5)

    launch_program(RUSTDESK_PATH, "rustdesk.exe", "RustDesk")
    launch_program(ANYDESK_PATH, "AnyDesk.exe", "AnyDesk")


if __name__ == "__main__":
    main()
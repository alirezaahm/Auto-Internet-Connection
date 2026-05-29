# AutoConnect: Automated Remote Desktop and Internet Connection Manager

This script automates the process of connecting to the internet (especially in captive portal environments) and launching your preferred remote desktop applications. It's designed to run on Windows and ensures your remote access tools are ready when you need them.
In previous days that we have no internet, this one of the way that could use college's
internet and servers.
This script help to be reconnect to the internet and control the server with remote
desktop controller.
I use RustDesk as remote controller, it support by 'AsanDesk', they set it on their 
own servers and could work with national internet ( fucking internet meli ).
This is no advertise for AsanDesk, I just use it.
Thanks for AsanDesk for providing their network free.


## Features

*   **Internet Connection Check:** Detects if you're connected to the internet, specifically designed to handle captive portals by attempting a login if not connected.
*   **Automated Login:** Attempts to log in to a specified web portal using provided credentials without requiring a browser.
*   **Remote Desktop Launch:** Automatically launches RustDesk and AnyDesk if they are not already running.
*   **Process Monitoring:** Checks if remote desktop applications are already running to avoid duplicate instances.
*   **Configurable:** Easily set your username, password, login URL, and paths to your remote desktop executables.

## Prerequisites

*   **Python 3:** This script requires Python 3 to be installed on your Windows machine. You can download it from [python.org](https://www.python.org/downloads/). Ensure you check the "Add Python to PATH" option during installation.
*   **`requests` library:** A Python library for making HTTP requests.
*   **`subprocess`, `os`, `time`:** These are standard Python libraries and do not require separate installation.
*   **Remote Desktop Applications:** RustDesk and AnyDesk must be installed at the paths specified in the script.

## Installation

1.  **Clone the Repository:**
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
cd YOUR_REPOSITORY_NAME

-->(Replace `YOUR_USERNAME` and `YOUR_REPOSITORY_NAME` with your actual GitHub username and repository name.)



2. Install Python Libraries:Open a command prompt or PowerShell and run:

''' pip install requests '''


3. Configure the Script:

Open the Python script (.py file) in a text editor.
Crucially, update the following variables:
	USERNAME: Your login username for the captive portal.
	PASSWORD: Your login password for the captive portal.
	LOGIN_URL: The exact URL of the login page that appears when you’re not connected.
	RUSTDESK_PATH: The full path to your rustdesk.exe file.
	ANYDESK_PATH: The full path to your AnyDesk.exe file.
Important Security Note: Storing credentials directly in the script is not recommended for highly sensitive environments. Consider environment variables or a more secure configuration management system for production use.


How to Use?
## manual:
	Double-click the .bat file you created.
	Alternatively, open a command prompt in the script’s directory and run: python your_script_name.py
## Automated Runs (Task Scheduler): See the “Windows Task Scheduler Setup” section below for instructions on how to schedule this script to run automatically on startup and regularly.



How run it automatically?


---

### Windows Task Scheduler Setup

This is how you'll set up the script to run automatically.

**A. Run on Startup:**

put both python script and bat file in one place.
Open Task Scheduler:
	Press Win + R, type taskschd.msc, and press Enter.
	Or, search for “Task Scheduler” in the Start Menu.
Create Basic Task:
In the right-hand “Actions” pane, click “Create Basic Task…”
Configure the Task:
Name: AutoConnect on Startup
Description: Launches remote desktop tools and ensures internet connection on system startup.
Click Next.
Trigger: Select “When the computer starts” and click Next.
Action: Select “Start a program” and click Next.
Program/script: Browse to and select your .bat file (e.g., run_autconnect.bat).
Add arguments (optional): Leave blank.
Start in (optional): Enter the directory where your .bat and .py files are located. This is important so the script can find relative paths if any.
Click Next.
Review the summary and click Finish.
Advanced Settings (Recommended):
Find your newly created task (AutoConnect on Startup) in the Task Scheduler Library.
Right-click it and select “Properties.”
Go to the “General” tab:
Select “Run whether user is logged on or not.” (This is crucial for it to run automatically without you logging in).
You might need to enter your Windows user password for this.
Check “Run with highest privileges” (this can help if the script needs admin rights to launch programs).
Go to the “Settings” tab:
You can adjust “Allow task to be run on demand,” “Run task as soon as possible after a scheduled start is missed,” and “If the task fails, restart every:” (e.g., every 1 minute, attempts: 3).
Click OK.
Run Every Hour (or Regularly):

You can create another task for hourly runs, or modify the existing one if you prefer.

Create a New Basic Task (following steps 1-4 above) or right-click your existing task and select “Properties” and then click “New…” under the “Triggers” tab.
Name: AutoConnect Hourly (or similar)
Trigger: Select “Daily” (or “Weekly” if that makes more sense). Click Next.
Daily:
Start: Set a start date and time.
Recur every: 1 days.
Check the box “Repeat task every:” and select 1 hour from the dropdown.
Set “for a duration of:” to Indefinitely or 1 day if you only want it to repeat within a 24-hour period.
Click Next.
Action: Same as before: “Start a program,” browse to your .bat file, and set the “Start in” directory.
Click Next, review, and Finish.
Advanced Settings: As with the startup task, right-click the new task, go to “Properties,” and configure “Run whether user is logged on or not” and “Run with highest privileges” for best results.


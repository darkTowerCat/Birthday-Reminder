# Second Brain (Windows + WSL)

A local, private “second brain” to track people’s birthdays, likes, dislikes, and relationships, with native Windows notifications.

This project is:
- PII-safe
- Offline-first
- No cloud services
- No sudo required
- Runs entirely in WSL

---

## Features

- Add, list, and manage people via a CLI
- Store data locally in SQLite (inside WSL)
- Windows toast notifications for upcoming birthdays
- Catch-up reminders if the computer was off
- Simple Python codebase, easy to extend
- No external dependencies required

---

## Project Structure

second_brain/
├── cli.py          # Command-line interface
├── run.py          # Birthday reminder + notifications
├── notify.py       # Windows toast notifications
├── init_db.py      # Initialize SQLite database
├── config.py       # Configuration values
├── README.md
├── data/
│   └── people.db   # SQLite database (local, PII-safe)
└── venv/ or .venv/ # Python virtual environment (not committed)

---

## Requirements

- Windows 10/11
- WSL (Ubuntu recommended)
- Internet access only for initial setup
- No root / sudo access required

---

## Setup (Fresh Machine)

1) Go to your project directory

cd ~/repos/second_brain

If it doesn’t exist yet:

mkdir -p ~/repos/second_brain
cd ~/repos/second_brain

2) Install uv (rootless Python + venv manager)

curl -LsSf https://astral.sh/uv/install.sh | bash

Close and reopen your WSL terminal after this step.

3) Create and activate the virtual environment

uv venv
source .venv/bin/activate

Verify:

python --version

You should see Python 3.12.x.

4) Initialize the database

python init_db.py

This creates data/people.db locally.

5) Run the CLI

python cli.py

You can now:
- Add people
- List people
- Exit safely

All data is stored locally.

---

## Windows Notifications

Windows toast notifications are sent via PowerShell commands invoked from WSL.  

1) Test notifications manually

python run.py

If any birthdays are upcoming within the configured reminder days (7 and 1 day), a Windows toast should appear.

2) Verify Windows notification settings

- Open Settings → System → Notifications & actions
- Ensure notifications are enabled for your account and for Windows apps
- Optional: Add SecondBrain to allowed apps if blocked

3) Schedule notifications automatically (optional)

**Option A: Windows Task Scheduler**

- Open Task Scheduler (type "Task Scheduler" in Windows search)
- Click **Create Basic Task…**
- Name the task (e.g., "SecondBrain Birthday Reminders")
- Trigger: Choose **Daily**, set the time (e.g., 9:00 AM)
- Action: Choose **Start a program**
- Program/script: `wsl.exe`
- Add arguments:

-d Ubuntu-24.04 -e bash -c "cd ~/repos/second_brain && source .venv/bin/activate && python run.py"

- Click Finish
- Optional: In **Properties** of the task, check "Run whether user is logged on or not" for reliability

- use BurntToast
Install-Module BurntToast -Scope CurrentUser
Import-Module BurntToast
New-BurntToastNotification -Text "Test", "Hello world!"
wsl.exe powershell.exe -Command "Import-Module BurntToast; New-BurntToastNotification -Text 'Birthday Reminder', '$(echo \"Birthday soon!\" )'"

**Option B: WSL cron**

- Edit crontab:

crontab -e

- Add the line:

0 9 * * * cd ~/repos/second_brain && source .venv/bin/activate && python run.py

Cron runs will also catch up missed reminders if the computer was off.

---

## How Birthday Notifications Work

- Reminders are sent 7 days and 1 day before a birthday (configurable)
- Each person has a last_notified field in the database
- If your computer is off on a reminder day:
  - The next run will catch up
  - Duplicate notifications are avoided

This makes it safe to run run.py daily.

---

## Configuration

Edit config.py:

DATE_FORMAT = "%Y-%m-%d"
REMIND_DAYS = [7, 1]
DB_PATH = "data/people.db"

---

## Security Notes

- All PII stays inside WSL
- No cloud sync or third-party services
- No system Python changes
- No sudo installs
- Easy to back up or encrypt at the filesystem level

For extra security, consider:
- BitLocker on Windows
- Keeping the project out of cloud-synced folders

---

## Common Commands

# Activate environment
source .venv/bin/activate

# Initialize DB (safe to re-run)
python init_db.py

# Manage people
python cli.py

# Run birthday reminders / notifications
python run.py

---

## Optional Next Steps

- Add mobile push notifications (Pushover / ntfy)
- Add encrypted SQLite (SQLCipher)
- Add AI-based gift suggestions (PII-safe prompts)

---

## Philosophy

This project is intentionally:
- Simple
- Local
- Auditable
- Long-lived

It’s designed to be something you can trust with personal information for years.


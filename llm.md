PROJECT SYNOPSIS — SECOND BRAIN (WINDOWS + WSL)

Goal
----
Build a long-lived, personal “second brain” to track people’s birthdays, likes, dislikes, and relationship context, and to send reminders ahead of birthdays with suggestions — while prioritizing privacy, simplicity, and local control.

Key Constraints
---------------
- Personal Identifiable Information (PII) is involved (names, birthdays, preferences).
- Cloud services and SaaS tools are intentionally avoided.
- No requirement (or ability) to use sudo/root in the environment.
- System must work on a Windows machine using WSL (Ubuntu).
- Tool should be understandable, auditable, and maintainable years later.
- Reliability matters more than cleverness.

High-Level Design Decisions
---------------------------

1. Local-Only Architecture
- All data is stored locally in SQLite inside WSL.
- No Notion, Slack, Zapier, Google Sheets, or hosted databases.
- Reason:
  - Minimizes PII exposure.
  - Reduces dependency on external services.
  - Ensures the system works offline.
  - Easier to reason about and audit.

2. SQLite Instead of a Server or Cloud DB
- SQLite chosen as the database.
- Reason:
  - Zero setup, zero networking.
  - Single-file database.
  - Excellent durability and performance for small personal datasets.
  - Easy backups and optional encryption later.
- Explicitly avoided:
  - Postgres / MySQL (overkill, operational burden).
  - Vector databases for primary storage (unnecessary complexity for structured PII).

3. WSL as a Security Boundary
- Data and scripts live inside WSL’s Linux filesystem.
- Reason:
  - Natural isolation from Windows user-space applications.
  - Lower risk of accidental cloud syncing (OneDrive, etc.).
  - Familiar Linux tooling.
- Windows is used only for notifications and scheduling.

4. Python for All Logic
- Python chosen as the single implementation language.
- Reason:
  - Strong standard library (SQLite, datetime).
  - Readable and maintainable.
  - No need for frameworks.
  - Easy future extension (AI suggestions, encryption, push notifications).

5. `uv` Instead of System Python, pip, or pyenv
- `uv` is used to install Python and manage virtual environments.
- Reason:
  - No sudo required.
  - Uses prebuilt Python binaries (no compiler needed).
  - Avoids modifying system Python.
  - Faster and more deterministic than pip.
- Explicitly avoided:
  - `apt install python3-venv` (requires root).
  - `pyenv` (requires a compiler).
  - Conda (too heavy for this use case).

6. Virtual Environment Per Project
- Each project has its own `.venv`.
- Reason:
  - Isolation.
  - Reproducibility.
  - No dependency leakage.
- The venv is not committed or shared.

7. No External Python Dependencies (Initial Version)
- Uses only Python standard library.
- Reason:
  - Fewer supply-chain risks.
  - Less breakage over time.
  - Easier troubleshooting.
- Dependencies can be added later only if clearly justified.

8. CLI-First Interaction Model
- People are added and managed via a command-line interface.
- Reason:
  - Simple.
  - Scriptable.
  - No UI framework overhead.
  - Easy to extend later (TUI, GUI, web if desired).

9. Windows Notifications via PowerShell
- Notifications are sent using Windows toast notifications invoked from WSL.
- Reason:
  - Native OS-level alerts.
  - No third-party services.
  - Works even though logic runs in WSL.

10. Catch-Up Reminder Logic
- The program does not assume it runs every day.
- If the computer is off during a reminder window:
  - The next run detects missed reminders.
  - Sends notifications without duplication.
- Reason:
  - Realistic usage.
  - No silent failures.
  - Reliable over long time spans.

11. Scheduling Deferred by Design
- Scheduling (Task Scheduler / cron) is optional and external.
- Reason:
  - Core logic remains simple and testable.
  - User can choose manual runs or automation.
  - Avoids coupling logic to OS-specific schedulers.

12. Avoidance of Vector Databases for Core Data
- Vector DBs were considered but not used for primary storage.
- Reason:
  - Birthdays and preferences are structured data.
  - SQLite is simpler, safer, and more appropriate.
  - Vector embeddings may be added later only for suggestion generation, not storage.

13. AI Usage Is Optional and Abstracted
- AI is not required for core functionality.
- If used later:
  - PII can be abstracted (e.g., “friend who likes hiking”).
  - No raw database is sent to an LLM.
- Reason:
  - Maintain privacy.
  - Avoid vendor lock-in.
  - Preserve core usefulness without AI.

Philosophy
----------
This system is intentionally:
- Local
- Boring
- Explicit
- Auditable
- Dependency-light

The goal is not maximum automation or novelty, but:
- Trust


import sqlite3
from datetime import date, datetime
from config import DB_PATH, DATE_FORMAT, REMIND_DAYS
from notify import notify_windows_burnttoast


def run():
    today = date.today()
    today_str = today.strftime(DATE_FORMAT)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    for row in cur.execute("SELECT * FROM people"):
        bday = datetime.strptime(row["birthday"], DATE_FORMAT).date()
        upcoming = bday.replace(year=today.year)
        if upcoming < today:
            upcoming = upcoming.replace(year=today.year + 1)

        days_until = (upcoming - today).days
        if days_until in REMIND_DAYS: #and row["last_notified"] != today_str:
            notify_windows_burnttoast(row, days_until)
            cur.execute(
                "UPDATE people SET last_notified = ? WHERE id = ?",
                (today_str, row["id"])
            )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    run()

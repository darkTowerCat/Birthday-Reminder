import sqlite3
from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    birthday DATE NOT NULL,
    likes TEXT,
    dislikes TEXT,
    relationship TEXT,
    notes TEXT,
    last_notified DATE
)
""")
conn.commit()
conn.close()
print("Database initialized!")

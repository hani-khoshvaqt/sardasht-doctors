import sqlite3

conn = sqlite3.connect("doctors.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialty TEXT NOT NULL,
    address TEXT,
    phone TEXT,
    hours TEXT
)
""")

conn.commit()
conn.close()
print("دیتابیس ساخته شد")
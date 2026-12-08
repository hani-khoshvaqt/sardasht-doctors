import sqlite3

conn = sqlite3.connect("doctors.db")

doctors = [
    ("دکتر نمونه 1", "دندانپزشک", "ادرس ازمایشی", "00000000000", "از 9 تا 13"),
    ("دکتر نمونه 2", "اطفال", "ادرس ازمایشی", "00000000000", "از 16 تا 20"),
    ("دکتر نمونه 3", "داخلی", "ادرس ازمایشی", "00000000000", "از 10 تا 14"),
]

conn.execute("DELETE FROM doctors")
conn.executemany(
    "INSERT INTO doctors (name, specialty, address, phone, hours) VALUES (?, ?, ?, ?, ?)",
    doctors
)
conn.commit()
conn.close()
print("OK")
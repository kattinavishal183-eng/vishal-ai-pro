import sqlite3

# Connect Database
conn = sqlite3.connect("student.db")

cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    hours REAL,
    attendance REAL,
    previous_marks REAL,
    prediction TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database Created Successfully!")

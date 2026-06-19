import sqlite3


conn = sqlite3.connect("history.db")

cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS scans(

id INTEGER PRIMARY KEY AUTOINCREMENT,

city TEXT,

alert TEXT,

result TEXT,

confidence REAL,

date TEXT

)
""")


conn.commit()

conn.close()


print("Database ready")
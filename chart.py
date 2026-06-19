import sqlite3
import matplotlib.pyplot as plt
import os

os.makedirs("static", exist_ok=True)

conn = sqlite3.connect("history.db")
cursor = conn.cursor()

cursor.execute("SELECT result FROM scans")
rows = cursor.fetchall()

conn.close()

real = 0
fake = 0

for row in rows:
    result = str(row[0])

    if "REAL" in result:
        real += 1
    elif "FAKE" in result:
        fake += 1

if real == 0 and fake == 0:
    real = 1
    fake = 1

plt.figure(figsize=(6,6))

plt.pie(
    [real, fake],
    labels=["Real Alert", "Fake Alert"],
    autopct="%1.1f%%"
)

plt.title("AI Weather Alert Detection")

plt.savefig("static/chart.png")

plt.close()

print("Chart created successfully")
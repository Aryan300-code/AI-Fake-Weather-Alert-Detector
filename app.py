from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import sqlite3
from datetime import datetime


app = Flask(__name__)


def setup_database():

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



setup_database()


df = pd.read_csv("dataset.csv")


X = df["text"]
y = df["label"]


vectorizer = TfidfVectorizer()

X_vector = vectorizer.fit_transform(X)


model = LogisticRegression()

model.fit(
    X_vector,
    y
)


@app.route("/", methods=["GET","POST"])
def home():

    result = None
    confidence = None
    city = None


    if request.method == "POST":


        city = request.form["city"]

        alert = request.form["alert"]



        vector = vectorizer.transform([alert])


        prediction = model.predict(vector)[0]


        probability = model.predict_proba(vector)[0]


        confidence = round(
            max(probability)*100,
            2
        )


        if prediction == 1:

            result = "✅ REAL WEATHER ALERT"

        else:

            result = "❌ FAKE WEATHER ALERT"





        

        conn = sqlite3.connect("history.db")

        cursor = conn.cursor()


        cursor.execute("""
        INSERT INTO scans
        (city,alert,result,confidence,date)

        VALUES(?,?,?,?,?)
        """,
        (
            city,
            alert,
            result,
            confidence,
            datetime.now().strftime("%d-%m-%Y %H:%M")
        ))


        conn.commit()

        conn.close()



    return render_template(
        "index.html",
        result=result,
        confidence=confidence,
        city=city
    )



@app.route("/history")
def history():


    conn = sqlite3.connect("history.db")

    cursor = conn.cursor()


    cursor.execute("""
    SELECT city,alert,result,confidence,date
    FROM scans
    ORDER BY id DESC
    """)


    scans = cursor.fetchall()


    conn.close()


    return render_template(
        "history.html",
        scans=scans
    )


@app.route("/dashboard")
def dashboard():


    conn = sqlite3.connect("history.db")

    cursor = conn.cursor()



    cursor.execute("""
    SELECT result,COUNT(*)
    FROM scans
    GROUP BY result
    """)



    data = cursor.fetchall()


    real = 0
    fake = 0



    for row in data:


        if "REAL" in row[0]:

            real = row[1]


        if "FAKE" in row[0]:

            fake = row[1]



    total = real + fake



    conn.close()



    return render_template(
        "dashboard.html",
        total=total,
        real=real,
        fake=fake
    )


if __name__ == "__main__":

    app.run(debug=True)
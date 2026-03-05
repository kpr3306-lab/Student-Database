from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DATABASE = "students.db"

# Create table if not exists
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT UNIQUE NOT NULL,
            sap_id TEXT UNIQUE NOT NULL,
            gender TEXT NOT NULL,
            course TEXT NOT NULL,
            stream TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        roll_no = request.form["roll_no"]
        sap_id = request.form["sap_id"]
        gender = request.form["gender"]
        course = request.form["course"]
        stream = request.form["stream"]

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO students (name, roll_no, sap_id, gender, course, stream)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (name, roll_no, sap_id, gender, course, stream))
            conn.commit()
        except:
            return "Roll No or SAP ID already exists!"
        finally:
            conn.close()

        return redirect(url_for("home"))

    return render_template("add_student.html")


@app.route("/search", methods=["GET", "POST"])
def search():
    student = None
    if request.method == "POST":
        query = request.form["query"]

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM students 
            WHERE roll_no=? OR sap_id=?
        """, (query, query))
        student = cursor.fetchone()
        conn.close()

    return render_template("search.html", student=student)


if __name__ == "__main__":
    app.run(debug=True)
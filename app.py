from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = "students.db"

def get_connection():
    return sqlite3.connect(DATABASE)

def create_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                course TEXT NOT NULL
            )
        """)

@app.route("/")
def index():
    with get_connection() as conn:
        students = conn.execute(
            "SELECT id, name, email, course FROM students ORDER BY id DESC"
        ).fetchall()
    return render_template("index.html", students=students)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        course = request.form["course"].strip()
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
                (name, email, course)
            )
        return redirect(url_for("index"))
    return render_template("add_student.html")

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    return redirect(url_for("index"))

if __name__ == "__main__":
    create_table()
    app.run(debug=True)

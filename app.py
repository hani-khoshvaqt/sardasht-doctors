import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    q = request.args.get("q", "")
    conn = sqlite3.connect("doctors.db")
    conn.row_factory = sqlite3.Row
    doctors = conn.execute(
        "SELECT * FROM doctors WHERE name LIKE ? OR specialty LIKE ?",
        (f"%{q}%", f"%{q}%")
    ).fetchall()
    conn.close()
    return render_template("index.html", doctors=doctors, q=q)

if __name__ == "__main__":
    app.run(debug=True)
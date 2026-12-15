import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/")
def home():
    q = request.args.get("q", "")
    conn = sqlite3.connect("doctors.db")
    conn.row_factory = sqlite3.Row
    doctors = conn.execute(
        "SELECT * FROM doctors WHERE name LIkE ? OR specialty LIKE ?",
        (f"%{q}%", f"%{q}%")
    ).fetchall()
    conn.close()
    return render_template("index.html", doctors=doctors, q=q)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        specialty = request.form["specialty"]
        address = request.form["address"]
        phone = request.form["phone"]
        hours = request.form["hours"]
        
        conn = sqlite3.connect("doctors.db")
        conn.execute(
            "INSERT INTO doctors (name, specialty, address, phone, hours) VALUES (?, ?, ?, ?, ?)",
        )
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("add.html")

@app.route("/delete/<int:doctor_id>", methods=["POST"])
def delete(doctor_id):
    conn = sqlite3.connect("doctors.db")
    conn.execute("DELETE FROM doctors WHERE id = ?", (doctor_id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
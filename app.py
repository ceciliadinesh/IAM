
from flask import Flask, request, session, redirect, url_for, render_template
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "my-secret-key"

# User database
users = {
    "admin": {
        "password": generate_password_hash("admin123"),
        "role": "admin"
    },
    "student": {
        "password": generate_password_hash("student123"),
        "role": "user"
    }
}

# Login page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = users.get(username)

        if user and check_password_hash(user["password"], password):
            session["username"] = username
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))

        return "Invalid credentials", 401

    return render_template("login.html")

# Protected dashboard
@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return "Login required", 401

    return render_template(
        "dashboard.html",
        username=session["username"],
        role=session["role"]
    )

# Admin-only page
@app.route("/admin")
def admin():
    if session.get("role") != "admin":
        return "Forbidden", 403

    return render_template("admin.html")

# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)

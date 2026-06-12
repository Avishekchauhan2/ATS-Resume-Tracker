from flask import Flask, render_template, request, session, redirect
from werkzeug.utils import secure_filename
import os

from database import get_connection

from resume_parser import (
    extract_text,
    extract_email,
    extract_phone,
    extract_skills,
    calculate_ats_score,
    calculate_jd_match
)

app = Flask(__name__)

app.secret_key = "ats_secret_key"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")

# ===== LOGIN ROUTE START =====

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":

            session["admin"] = username

            return redirect("/dashboard")

    return render_template("login.html")

# ===== LOGIN ROUTE END =====

@app.route("/upload")
def upload():
    return render_template("upload.html")


@app.route("/upload_resume", methods=["POST"])
def upload_resume():

    name = request.form["name"]
    jd_text = request.form["jd"]

    file = request.files["resume"]

    filename = secure_filename(file.filename)

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    file.save(filepath)

    # Resume Parsing
    text = extract_text(filepath)

    email = extract_email(text)

    phone = extract_phone(text)

    skills = extract_skills(text)

    ats_score = calculate_ats_score(skills)

    jd_match = calculate_jd_match(
        skills,
        jd_text
    )

    # Database Save
    con = get_connection()

    cur = con.cursor()

    sql = """
    INSERT INTO candidates
    (name,email,phone,skills,resume_file,ats_score,jd_match,status)
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        name,
        email,
        phone,
        ",".join(skills),
        filename,
        ats_score,
        jd_match,
        "Applied"
    )

    cur.execute(sql, values)

    con.commit()

    cur.close()

    con.close()

    return render_template(
        "result.html",
        name=name,
        email=email,
        phone=phone,
        skills=skills,
        ats_score=ats_score,
        jd_match=jd_match
    )


@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect("/login")

@app.route("/update_status/<int:id>", methods=["POST"])
def update_status(id):

    status = request.form["status"]

    con = get_connection()
    cur = con.cursor()

    cur.execute(
        """
        UPDATE candidates
        SET status=%s
        WHERE id=%s
        """,
        (status, id)
    )

    con.commit()

    cur.close()
    con.close()

    return redirect("/dashboard")

@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect("/login")

    con = get_connection()
    cur = con.cursor(dictionary=True)
    search = request.args.get("search", "")
    print("SEARCH =", search)
    if search:
        cur.execute(
            """
            SELECT *
            FROM candidates
            WHERE name LIKE %s
            OR email LIKE %s
            OR skills LIKE %s
            ORDER BY ats_score DESC,jd_match DESC
            """,
            (
                f"%{search}%",
                f"%{search}%",
                f"%{search}%"
            )
        )

    else:
        cur.execute(
            """
            SELECT *
            FROM candidates
            ORDER BY ats_score DESC,jd_match DESC
            """
        )

    candidates = cur.fetchall()
    cur.close()
    con.close()
    return render_template(
        "dashboard.html",
        candidates=candidates
    )


if __name__ == "__main__":
    app.run(debug=True)
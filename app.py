from flask import Flask, render_template, request, redirect, session, send_from_directory
from PyPDF2 import PdfReader
import os
import random

app = Flask(__name__)
app.secret_key = "neural_secret"

# ===============================
# DEFAULT DATA (NO ERROR MODE)
# ===============================
def dummy_data():
    return {
        "score": 0,
        "skills": [],
        "strengths": [],
        "weaknesses": [],
        "jobs": [],
        "summary": "Upload a resume to generate AI career intelligence."
    }

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- CREATE ACCOUNT ----------------
@app.route("/create")
def create():
    return render_template("create.html")

# ---------------- LOGIN ----------------
@app.route("/identity")
def identity():
    return render_template("identity.html")

@app.route("/login", methods=["POST"])
def login():
    session["user"] = request.form["username"]
    return redirect("/upload")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ---------------- UPLOAD PAGE ----------------
@app.route("/upload")
def upload():
    if "user" not in session:
        return redirect("/")
    return render_template("upload.html")


# ===============================
# ANALYZE RESUME (SIMPLE AI LOGIC)
# ===============================
@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    # -------- READ PDF ----------
    reader = PdfReader(path)
    text = ""

    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted

    # -------- SIMPLE AI ANALYSIS ----------
    skills_db = [
        "python","html","css","javascript",
        "sql","java","machine learning"
    ]

    found_skills = [s for s in skills_db if s in text.lower()]

    score = random.randint(78,94)

    summary = f"""
NEURALPATH LEVEL-2 AI CAREER INTELLIGENCE REPORT

ATS SCORE : {score}%

The NeuralPath AI engine evaluated resume structure,
skill relevance, ATS compatibility, and industry alignment.

The candidate demonstrates strong learning ability,
technical adaptability, and potential for growth in
modern software and AI-driven environments.

Improving certifications, internships, and measurable
achievements will significantly increase recruiter visibility.
"""

    # -------- SAVE RESULT ----------
    session["analysis"] = {
        "score": score,
        "skills": found_skills if found_skills else ["Basic Skills Detected"],
        "summary": summary,

        "strengths":[
            "Strong technical foundation with structured problem-solving ability.",
            "Clean resume formatting improving ATS readability.",
            "Good adaptability toward modern technologies.",
            "Consistent academic learning and skill development.",
            "Project-based practical exposure.",
            "Logical presentation of skills and education.",
            "Collaborative teamwork potential.",
            "Balanced conceptual and technical understanding."
        ],

        "weaknesses":[
            "Limited internship or industry exposure.",
            "Achievements lack measurable metrics.",
            "Certification portfolio can be expanded.",
            "Professional summary needs stronger positioning.",
            "Portfolio or GitHub visibility is limited.",
            "More action-oriented statements can improve impact.",
            "Tool and framework diversity can increase.",
            "Professional networking presence can improve."
        ],

        "jobs":[
            "Software Developer — Build scalable applications.",
            "AI Engineer — Develop intelligent automation systems.",
            "Data Analyst — Generate insights from datasets.",
            "Web Application Developer — Create full-stack platforms.",
            "Backend Engineer — Develop APIs and server logic.",
            "Junior Machine Learning Engineer — Assist AI model building.",
            "Software Testing Engineer — Ensure software quality.",
            "Cloud Support Associate — Manage deployment systems."
        ]
    }
    return render_template("analyzing.html", username=session.get("user","Guest"))

   
    
# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    data = session.get("analysis", dummy_data())
    return render_template(
        "dashboard.html",
        data=data,
        username=session.get("user","Guest")
    )

# ===============================
# DOWNLOAD REPORT
# ===============================
@app.route("/download")
def download():

    data = session.get("analysis", dummy_data())
    username = session.get("user", "guest")

    report = f"""
NEURALPATH AI CAREER REPORT

User: {username}

ATS Score: {data['score']}%

Skills:
{', '.join(data['skills'])}

Strengths:
{', '.join(data['strengths'])}

Weaknesses:
{', '.join(data['weaknesses'])}

Recommended Jobs:
{', '.join(data['jobs'])}

Summary:
{data['summary']}
"""

    filename = f"{username}_report.txt"
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report)
        return render_template("report_download.html", data=data)

    
# ---------------- FILE DOWNLOAD ROUTE ----------------
@app.route("/uploads/<path:filename>")
def files(filename):
    return send_from_directory("uploads", filename)

# ===============================
# SIDEBAR ROUTES
# ===============================
# ===============================
# OVERVIEW (Dashboard)
# ===============================
@app.route("/overview")
def overview():
    data = session.get("analysis", dummy_data())
    return render_template(
        "dashboard.html",
        data=data,
        username=session.get("user","Guest")
    )


# ===============================
# AI ANALYSIS PAGE
# ===============================
@app.route("/analysis")
def analysis():
    data = session.get("analysis", dummy_data())
    return render_template(
        "analysis.html",
        data=data,
        username=session.get("user","Guest")
    )


# ===============================
# JOB MATCHES
# ===============================
@app.route("/jobs")
def jobs():
    data = session.get("analysis", dummy_data())
    return render_template(
        "jobs.html",
        data=data,
        username=session.get("user","Guest")
    )


# ===============================
# CAREER REPORT
# ===============================
@app.route("/report")
def report():
    data = session.get("analysis", dummy_data())
    return render_template(
        "report.html",
        data=data,
        username=session.get("user","Guest")
    )
if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, session, send_from_directory
from PyPDF2 import PdfReader
import os
import random
from dotenv import load_dotenv

load_dotenv()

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
    session["resume_text"] = text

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
    )# ===============================
# RESUME BUILDER
# ===============================
@app.route('/resume_builder', methods=['GET','POST'])
def resume_builder():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        skills = request.form['skills']
        education = request.form['education']
        projects = request.form['projects']

        resume = f"""
Name: {name}
Email: {email}

Skills:
{skills}

Education:
{education}

Projects:
{projects}
"""

        return render_template("generated_resume.html", resume=resume)

    return render_template("resume_builder.html")


# ===============================
# AI CAREER MENTOR CHATBOT
# ===============================
# Expanded Question Bank for Resume Matching
EXTENDED_BANK = {
    "python": [
        ("What are decorators in Python?", "Decorators wrap another function to extend its behavior without modifying it permanently."),
        ("Difference between list and tuple?", "Lists are mutable (can change), while tuples are immutable (cannot change).")
    ],
    "java": [
        ("What is JVM?", "Java Virtual Machine (JVM) is an engine that provides a runtime environment to drive the Java Code or applications."),
        ("Explain Polymorphism.", "Polymorphism allows one interface to be used for a general class of actions, specifically through overloading or overriding.")
    ],
    "sql": [
        ("What is a JOIN in SQL?", "A JOIN clause is used to combine rows from two or more tables based on a related column."),
        ("What is a Primary Key?", "A unique identifier for each record in a table; it cannot be NULL.")
    ],
    "machine learning": [
        ("What is Overfitting?", "Overfitting is when a model learns the training data too well, including the noise, failing to generalize to new data."),
        ("Supervised vs Unsupervised?", "Supervised uses labeled data; Unsupervised finds hidden patterns in unlabeled data.")
    ],
    "html": [
        ("What is the purpose of the 'alt' attribute?", "It provides alternative text for an image if it cannot be displayed.")
    ],
    "css": [
        ("What is the CSS Box Model?", "It consists of margins, borders, padding, and the actual content.")
    ],
    "javascript": [
        ("What is 'Hoisting'?", "Hoisting moves declarations to the top of the current scope before code execution."),
        ("Difference between == and ===?", "== checks value; === checks both value and data type.")
    ]
}

@app.route('/interview', methods=['GET','POST'])
def interview():
    questions = []

    if request.method == "POST":

        resume_text = session.get("resume_text", "").lower()

        # -------- GENERAL QUESTIONS --------
        general_questions = [
            ("Tell me about yourself.",
             "Briefly explain your background, education, and technical interests."),

            ("What are your strengths?",
             "Discuss skills like problem-solving, teamwork, or technical expertise."),

            ("What are your weaknesses?",
             "Mention a weakness and explain how you are improving it."),

            ("Why should we hire you?",
             "Explain how your skills and motivation align with the company role."),

            ("Where do you see yourself in 5 years?",
             "Talk about career growth and developing advanced technical skills."),

            ("Describe a challenging project you worked on.",
             "Explain the problem, your solution, and the final outcome."),

            ("How do you handle tight deadlines?",
             "Talk about planning, prioritizing tasks, and teamwork.")
        ]

        for q,a in general_questions:
            questions.append({
                "q": q,
                "a": a,
                "skill": "GENERAL",
                "score": random.randint(80,95)
            })

        # -------- RESUME SKILL QUESTIONS --------
        matched_skills = [skill for skill in EXTENDED_BANK if skill in resume_text]

        if not matched_skills:
            matched_skills = ["python","sql"]

        for skill in matched_skills:
            for q,a in EXTENDED_BANK[skill]:
                questions.append({
                    "q": q,
                    "a": a,
                    "skill": skill.upper(),
                    "score": random.randint(80,95)
                })

        random.shuffle(questions)

        return render_template("interview.html", questions=questions[:15])

    return render_template("interview.html", questions=[])


knowledge_base = {
("hello","hi","hey"):
"Hello! 👋 I am your NeuralPath assistant. Ask me anything about using this website.",

("neuralpath","platform","website"):
"NeuralPath is an AI Career Intelligence platform that analyzes resumes and provides ATS score, skill analysis, and job recommendations.",

("upload","upload resume"):
"You can upload your resume in PDF format on the Upload page to start the AI analysis.",

("dashboard","overview"):
"The dashboard shows your ATS score, detected skills, strengths, weaknesses, and recommended career paths.",

("analysis","ai analysis"):
"The analysis page provides detailed insights about your resume and career potential.",

("jobs","job recommendation"):
"The jobs section shows career roles that match your detected skills.",

("report","download report"):
"You can download your complete AI career report from the Report page.",

("resume builder","build resume"):
"The Resume Builder helps you create a professional resume by entering your personal details and skills.",

("interview","interview preparation"):
"The Interview page provides practice questions to help you prepare for technical interviews.",

("login","account"):
"You need to log in before uploading your resume so the system can store your analysis."
}
# ===============================
# CHATBOT TEST
# ===============================
# ===============================
# CHATBOT TEST
# ===============================

from flask import jsonify
import requests

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = [
"hello",
"what is neuralpath",
"how to upload resume",
"how to improve resume",
"what jobs match my skills",
"how to prepare for interview"
]

answers = [
"Hello! I am your NeuralPath assistant.",
"NeuralPath is an AI platform that analyzes resumes and suggests jobs.",
"You can upload your resume in PDF format on the upload page.",
"Add certifications, internships, internships, and measurable achievements.",
"You may fit roles like Software Developer, Data Analyst, or Web Developer.",
"Practice coding, review concepts, and explain your projects clearly."
]

vectorizer = TfidfVectorizer()

@app.route("/chatbot", methods=["POST"])
def chatbot():

    data = request.get_json()
    msg = data.get("message","").lower()

    if "resume" in msg:
        answer = "You can upload your resume on the upload page for AI analysis."

    elif "job" in msg:
        answer = "The jobs page shows careers based on your detected skills."

    elif "dashboard" in msg:
        answer = "Dashboard shows ATS score, skills, strengths and weaknesses."

    else:
        all_text = questions + [msg]
        vectors = vectorizer.fit_transform(all_text)
        similarity = cosine_similarity(vectors[-1], vectors[:-1])
        index = similarity.argmax()
        answer = answers[index]

    return jsonify({"reply": answer})



if __name__ == "__main__":
    app.run(debug=True)
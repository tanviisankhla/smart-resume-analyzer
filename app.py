from flask import Flask, render_template, request
import fitz
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

SKILLS = [
    "python", "java", "c++", "html", "css", "javascript", "bootstrap",
    "react", "node.js", "flask", "django", "sql", "mysql", "sqlite",
    "mongodb", "dbms", "git", "github", "api", "rest api",
    "machine learning", "data analysis", "excel", "power bi",
    "cloud", "aws", "azure", "communication", "problem solving"
]

def extract_text(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text()
    doc.close()
    return text.lower()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    resume = request.files["resume"]
    jd = request.form["job_description"].lower()

    path = os.path.join(UPLOAD_FOLDER, resume.filename)
    resume.save(path)

    resume_text = extract_text(path)

    jd_skills = [s for s in SKILLS if s in jd]
    matched = [s for s in jd_skills if s in resume_text]
    missing = [s for s in jd_skills if s not in resume_text]

    score = int((len(matched) / len(jd_skills)) * 100) if jd_skills else 0

    if score >= 80:
        color = "#28a745"
    elif score >= 50:
        color = "#ffc107"
    else:
        color = "#dc3545"

    return render_template(
        "result.html",
        score=score,
        matched=matched,
        missing=missing,
        color=color
    )

if __name__ == "__main__":
    app.run(debug=True)
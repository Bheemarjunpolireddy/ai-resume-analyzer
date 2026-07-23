from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import re
from datetime import datetime

app = Flask(__name__)
DB_NAME = "analyzer.db"

# ---------- Database setup ----------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            job_role TEXT,
            match_score REAL,
            matched_keywords TEXT,
            missing_keywords TEXT,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

# ---------- Keyword sets per role (simple rule-based "AI" logic) ----------
ROLE_KEYWORDS = {
    "software engineer": [
        "python", "java", "c++", "data structures", "algorithms", "git",
        "sql", "api", "rest", "oop", "debugging", "testing", "agile",
        "system design", "flask", "django", "javascript"
    ],
    "full stack developer": [
        "html", "css", "javascript", "react", "node", "flask", "sql",
        "api", "rest", "git", "responsive design", "database", "backend",
        "frontend", "deployment"
    ],
    "data analyst": [
        "sql", "python", "excel", "tableau", "power bi", "statistics",
        "data visualization", "pandas", "numpy", "reporting", "dashboards"
    ]
}


def extract_text_from_file(filepath):
    """Basic text extraction for .txt resumes. Extend with PyPDF2/docx for PDFs/Word."""
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().lower()


def analyze_resume(text, role):
    keywords = ROLE_KEYWORDS.get(role.lower(), [])
    matched = [kw for kw in keywords if kw in text]
    missing = [kw for kw in keywords if kw not in text]
    score = round((len(matched) / len(keywords)) * 100, 2) if keywords else 0
    return score, matched, missing


# ---------- Routes ----------
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        job_role = request.form.get("job_role", "software engineer")
        resume_text = request.form.get("resume_text", "").lower()

        score, matched, missing = analyze_resume(resume_text, job_role)

        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute('''
            INSERT INTO analysis (filename, job_role, match_score, matched_keywords, missing_keywords, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ("pasted_text", job_role, score, ", ".join(matched), ", ".join(missing),
              datetime.now().strftime("%Y-%m-%d %H:%M")))
        conn.commit()
        conn.close()

        result = {
            "score": score,
            "matched": matched,
            "missing": missing,
            "role": job_role
        }

    return render_template("index.html", result=result)


@app.route("/history")
def history():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT job_role, match_score, created_at FROM analysis ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return render_template("history.html", rows=rows)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)

# AI Resume Keyword Analyzer

A full-stack Flask web app that analyzes resume text against role-specific keyword sets (Software Engineer, Full Stack Developer, Data Analyst) and gives an instant match score — similar to how ATS (Applicant Tracking Systems) filter resumes.

## Features
- Paste resume text and select a target job role
- Get a match score (%) based on keyword coverage
- See matched vs missing keywords to improve your resume
- All analyses are stored in a SQLite database
- View history of past analyses

## Tech Stack
- **Backend:** Python, Flask
- **Database:** SQLite (via sqlite3)
- **Frontend:** HTML, CSS, Jinja2 templating

## How to Run
1. Install dependencies:
   ```
   pip install flask
   ```
2. Run the app:
   ```
   python app.py
   ```
3. Open your browser at `http://127.0.0.1:5000`

## Future Improvements
- Support PDF/DOCX resume uploads (PyPDF2 / python-docx)
- Replace rule-based keyword matching with an actual NLP model (spaCy) or LLM API call for smarter analysis
- Add user login so people can track their resume history over time
- Deploy live on Render/PythonAnywhere

## What I Learned
- Building a Flask app with database persistence (CRUD with SQLite)
- Designing a simple rule-based text analysis engine
- Structuring a multi-page Flask app with templates and static files
- How ATS-style resume screening works in practice

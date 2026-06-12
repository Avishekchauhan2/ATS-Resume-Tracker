# ATS Resume Tracker

A Flask-based Applicant Tracking System (ATS) that helps recruiters analyze resumes against job descriptions.

## Features

- Resume Upload
- Resume Parsing
- Skills Extraction
- ATS Score Calculation
- JD Match Percentage
- Candidate Dashboard
- Ranking Based on ATS Score

## Technology Stack

- Python
- Flask
- MySQL
- HTML
- CSS
- Bootstrap

## Project Structure

```text
ATS PROJECT CODE
├── app.py
├── config.py
├── database.py
├── matcher.py
├── resume_parser.py
├── ats.sql
├── requirements.txt
├── templates/
├── static/
└── uploads/
```

## Database Setup

1. Open MySQL Workbench
2. Run the SQL script from `ats.sql`
3. Create the database and tables

## Configuration

Update `config.py` with your MySQL credentials:

```python
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "your_password"
DB_NAME = "ats_db"
```

## Installation

```bash
pip install -r requirements.txt
python app.py
```

## Author

Avishek Kumar
import PyPDF2
import docx
import re

skills_db = [
    "python",
    "java",
    "sql",
    "mysql",
    "html",
    "css",
    "javascript",
    "bootstrap",
    "react",
    "flask",
    "django",
    "machine learning",
    "power bi",
    "excel"
]

def extract_text(path):

    text = ""

    if path.endswith(".pdf"):

        with open(path, "rb") as file:

            pdf = PyPDF2.PdfReader(file)

            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text

    elif path.endswith(".docx"):

        doc = docx.Document(path)

        for para in doc.paragraphs:
            text += para.text

    return text


def extract_email(text):

    email = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return email[0] if email else ""


def extract_phone(text):

    phone = re.findall(
        r"\+?\d[\d -]{8,12}\d",
        text
    )

    return phone[0] if phone else ""


def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in skills_db:

        if skill in text:
            found_skills.append(skill)

    return found_skills

def calculate_ats_score(skills):

    score = 0

    scoring = {
        "python": 15,
        "java": 10,
        "sql": 15,
        "mysql": 10,
        "html": 5,
        "css": 5,
        "javascript": 10,
        "bootstrap": 5,
        "react": 10,
        "flask": 10,
        "django": 10,
        "machine learning": 20,
        "power bi": 15,
        "excel": 10
    }

    for skill in skills:
        if skill in scoring:
            score += scoring[skill]

    return min(score, 100)

def calculate_jd_match(resume_skills, jd_text):

    jd_text = jd_text.lower()

    matched = 0

    for skill in resume_skills:
        if skill.lower() in jd_text:
            matched += 1

    if len(resume_skills) == 0:
        return 0

    return round((matched / len(resume_skills)) * 100, 2)
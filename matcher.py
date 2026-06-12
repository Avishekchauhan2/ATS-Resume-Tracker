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
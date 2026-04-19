import re

def clean_text(text):
    if not text:
        return ""
    text = text.replace("\n", " ")
    text = re.sub(r"[^a-zA-Z0-9+#./ ]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text.lower()

def extract_keywords_from_jd(jd_text):
    common_words = {
        "the", "and", "or", "for", "with", "a", "an", "to", "of", "in", "on",
        "is", "are", "as", "at", "by", "be", "will", "this", "that", "from",
        "we", "you", "your", "our", "their", "it", "role", "job", "candidate",
        "experience", "skills", "responsible", "required", "preferred"
    }

    cleaned = clean_text(jd_text)
    words = cleaned.split()

    keywords = []
    for word in words:
        if len(word) > 2 and word not in common_words and word not in keywords:
            keywords.append(word)

    return keywords[:20]

def calculate_ats_score(resume_text, jd_text):
    resume_clean = clean_text(resume_text)
    jd_keywords = extract_keywords_from_jd(jd_text)

    if not jd_keywords:
        return 0

    matched = sum(1 for kw in jd_keywords if kw in resume_clean)
    score = int((matched / len(jd_keywords)) * 100)
    return min(score, 100)

def get_missing_keywords(resume_text, jd_text):
    resume_clean = clean_text(resume_text)
    jd_keywords = extract_keywords_from_jd(jd_text)

    missing = [kw for kw in jd_keywords if kw not in resume_clean]
    return missing[:8]

def get_resume_sections_visibility(resume_text):
    text = resume_text.lower()

    visibility = {
        "skills": "skills" in text,
        "projects": "project" in text or "projects" in text,
        "education": "education" in text,
        "experience": "experience" in text,
        "certifications": "certification" in text or "certifications" in text
    }
    return visibility

def recruiter_glance_feedback(resume_text):
    visibility = get_resume_sections_visibility(resume_text)
    feedback = []

    if not visibility["skills"]:
        feedback.append("Skills section is not clearly visible.")
    if not visibility["projects"]:
        feedback.append("Projects section may be missing or hard to notice.")
    if visibility["education"] and not visibility["projects"]:
        feedback.append("Education dominates more than projects.")
    if not visibility["experience"]:
        feedback.append("Experience section is not easily noticeable.")

    if not feedback:
        feedback.append("Your resume has a reasonably visible structure for a quick recruiter scan.")

    return feedback

def rewrite_resume(resume_text, jd_text):
    missing = get_missing_keywords(resume_text, jd_text)

    improved_points = [
        "Developed and delivered project features aligned with job-specific technical requirements.",
        "Built practical applications using relevant tools and technologies mentioned in the job description.",
        "Improved problem-solving, implementation, and deployment skills through hands-on academic and personal projects."
    ]

    if missing:
        improved_points.append(
            f"Consider including these missing keywords naturally where relevant: {', '.join(missing[:5])}."
        )

    return "\n".join([f"• {point}" for point in improved_points])
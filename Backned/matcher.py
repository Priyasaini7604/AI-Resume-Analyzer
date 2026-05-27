from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_score(resume_text, job_description):
    if not resume_text or not job_description:
        return 0

    skills_list = [
        "python",
        "java",
        "react",
        "django",
        "flask",
        "sql",
        "machine learning",
        "html",
        "css",
        "javascript",
        "power bi",
        "data analytics",
        "excel",
        "mongodb",
        "node.js",
        "express.js",
        "bootstrap",
        "git",
        "github",
        "data analysis",
        "pandas",
        "numpy"
    ]

    resume_lower = resume_text.lower()
    jd_lower = job_description.lower()

    required_skills = []
    matched_skills = []

    for skill in skills_list:
        if skill in jd_lower:
            required_skills.append(skill)

    for skill in required_skills:
        if skill in resume_lower:
            matched_skills.append(skill)

    if len(required_skills) > 0:
        skill_score = (len(matched_skills) / len(required_skills)) * 100
    else:
        skill_score = 0

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    text_score = similarity[0][0] * 100

    final_score = (skill_score * 0.7) + (text_score * 0.3)

    return round(final_score, 2)


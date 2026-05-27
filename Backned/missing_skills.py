def find_missing_skills(resume_skills, job_description):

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
        "data analytics"
    ]

    job_description = job_description.lower()

    # resume skills ko lowercase me normalize karo
    resume_skills = [skill.lower().strip() for skill in resume_skills]

    required_skills = []

    for skill in skills_list:
        if skill.lower() in job_description:
            required_skills.append(skill)

    missing_skills = []

    for skill in required_skills:
        if skill not in resume_skills:
            missing_skills.append(skill)

    return missing_skills
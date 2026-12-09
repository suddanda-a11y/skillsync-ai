
SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python", "Java", "C", "C++", "JavaScript"
    ],
    "AI and Machine Learning": [
        "Machine Learning", "Deep Learning",
        "Artificial Intelligence", "Data Science",
        "Pandas", "NumPy", "Scikit-learn",
        "TensorFlow", "PyTorch"
    ],
    "Web Development": [
        "HTML", "CSS", "React", "Node.js",
        "Flask", "Django", "Streamlit"
    ],
    "Database Management": [
        "SQL", "DBMS"
    ],
    "Core Computer Science": [
        "Data Structures", "Algorithms",
        "Operating Systems", "Computer Networks"
    ],
    "Development Tools": [
        "Git", "GitHub"
    ]
}


def analyze_skill_gaps(resume_skills, required_skills):

    resume_set = {
        skill.lower() for skill in resume_skills
    }

    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in resume_set
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in resume_set
    ]

    total_skills = len(required_skills)
    matched_count = len(matched_skills)
    missing_count = len(missing_skills)

    if total_skills > 0:
        coverage = round(
            matched_count / total_skills * 100, 2
        )
        gap = round(
            missing_count / total_skills * 100, 2
        )
    else:
        coverage = 0
        gap = 0

    category_results = []

    for category, category_skills in SKILL_CATEGORIES.items():

        category_required = [
            skill for skill in required_skills
            if skill.lower() in {
                item.lower() for item in category_skills
            }
        ]

        if not category_required:
            continue

        category_matched = [
            skill for skill in category_required
            if skill.lower() in resume_set
        ]

        category_missing = [
            skill for skill in category_required
            if skill.lower() not in resume_set
        ]

        category_coverage = round(
            len(category_matched) / len(category_required) * 100,
            2
        )

        category_results.append({
            "category": category,
            "total": len(category_required),
            "matched": len(category_matched),
            "missing": len(category_missing),
            "coverage": category_coverage,
            "missing_skills": category_missing
        })

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "total_skills": total_skills,
        "matched_count": matched_count,
        "missing_count": missing_count,
        "coverage_percentage": coverage,
        "gap_percentage": gap,
        "category_results": category_results
    }


def find_missing_skills(resume_skills, required_skills):

    # Convert skills into lowercase sets
    resume_set = set(
        skill.lower() for skill in resume_skills
    )

    required_set = set(
        skill.lower() for skill in required_skills
    )

    # Find skills missing from resume
    missing = required_set - resume_set

    # Return original skill names
    missing_skills = [
        skill for skill in required_skills
        if skill.lower() in missing
    ]

    return missing_skills


def generate_recommendations(missing_skills):

    recommendations = {
        "python": "Practice Python basics, functions and OOP.",
        "java": "Learn Java programming and object-oriented concepts.",
        "sql": "Practice SQL queries, joins and subqueries.",
        "machine learning": "Study supervised and unsupervised learning.",
        "pandas": "Practice data manipulation using Pandas.",
        "numpy": "Learn NumPy arrays and numerical operations.",
        "git": "Learn Git commands and GitHub workflows.",
        "flask": "Build simple web applications using Flask.",
        "react": "Learn React components, props and hooks.",
        "data structures": "Practice arrays, linked lists, stacks and queues.",
        "algorithms": "Practice searching, sorting and problem-solving.",
        "scikit-learn": "Build ML models using Scikit-learn."
    }

    learning_plan = []

    for skill in missing_skills:

        suggestion = recommendations.get(
            skill.lower(),
            f"Study {skill} and build a small practical project."
        )

        learning_plan.append({
            "skill": skill,
            "recommendation": suggestion
        })

    return learning_plan

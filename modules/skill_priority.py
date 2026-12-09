
def analyze_skill_priority(missing_skills):

    high_priority = [
        "Python", "Java", "C++", "SQL",
        "Machine Learning", "Data Structures",
        "Algorithms", "JavaScript"
    ]

    medium_priority = [
        "Pandas", "NumPy", "Scikit-learn",
        "React", "Node.js", "Flask",
        "Django", "DBMS", "Git",
        "Computer Networks", "Operating Systems"
    ]

    priority_results = []

    for skill in missing_skills:

        if skill in high_priority:
            priority = "High"
            reason = "Important foundational or core technical skill."

        elif skill in medium_priority:
            priority = "Medium"
            reason = "Useful supporting skill for technical roles."

        else:
            priority = "Low"
            reason = "Additional skill that can strengthen your profile."

        priority_results.append({
            "skill": skill,
            "priority": priority,
            "reason": reason
        })

    return priority_results

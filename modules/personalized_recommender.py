CAREER_ROLES = {
    "AI/ML Developer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "Data Science",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "SQL"
    ],

    "Software Developer": [
        "Python",
        "Java",
        "C++",
        "Data Structures",
        "Algorithms",
        "DBMS",
        "Git"
    ],

    "Full Stack Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "SQL",
        "Git"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Pandas",
        "NumPy",
        "Data Science"
    ]
}


LEARNING_LEVELS = {
    "Beginner": "Start with fundamentals and simple exercises.",
    "Intermediate": "Practice real-world problems and build projects.",
    "Advanced": "Work on complex projects and optimize solutions."
}


SKILL_PROJECTS = {
    "Python": "Build a Student Management System.",
    "Java": "Build a Library Management System.",
    "SQL": "Design and query a College Database.",
    "Machine Learning": "Build an Iris Flower Classification Model.",
    "Deep Learning": "Build an Image Classification Model.",
    "Pandas": "Perform Exploratory Data Analysis on a dataset.",
    "NumPy": "Build a Numerical Data Analysis Tool.",
    "Data Structures": "Implement a Stack and Queue Application.",
    "Algorithms": "Build a Sorting Algorithm Visualizer.",
    "HTML": "Create a Personal Portfolio Website.",
    "CSS": "Build a Responsive Landing Page.",
    "JavaScript": "Create an Interactive To-Do Application.",
    "React": "Build a React Task Management Application.",
    "Node.js": "Build a Simple REST API.",
    "Flask": "Build a Resume Analysis Web Application.",
    "Django": "Build a Student Portal.",
    "Git": "Manage a project using Git and GitHub.",
    "DBMS": "Design a College Database System.",
    "Scikit-learn": "Build a Classification Model."
}


SKILL_RESOURCES = {
    "Python": "https://docs.python.org/3/tutorial/",
    "Java": "https://dev.java/learn/",
    "SQL": "https://www.w3schools.com/sql/",
    "Machine Learning": "https://scikit-learn.org/stable/",
    "Deep Learning": "https://www.tensorflow.org/tutorials",
    "Pandas": "https://pandas.pydata.org/docs/",
    "NumPy": "https://numpy.org/learn/",
    "HTML": "https://developer.mozilla.org/en-US/docs/Web/HTML",
    "CSS": "https://developer.mozilla.org/en-US/docs/Web/CSS",
    "JavaScript": "https://developer.mozilla.org/en-US/docs/Web/JavaScript",
    "React": "https://react.dev/learn",
    "Node.js": "https://nodejs.org/en/learn",
    "Flask": "https://flask.palletsprojects.com/",
    "Django": "https://docs.djangoproject.com/",
    "Git": "https://git-scm.com/doc",
    "Scikit-learn": "https://scikit-learn.org/stable/user_guide.html"
}


def generate_personalized_recommendations(
    missing_skills,
    target_role,
    experience_level
):

    recommendations = []

    role_skills = CAREER_ROLES.get(
        target_role,
        []
    )

    for skill in missing_skills:

        if skill in role_skills:
            relevance = "High"
        else:
            relevance = "Additional"

        if experience_level == "Beginner":
            learning_task = (
                f"Learn the fundamentals of {skill}, "
                "understand basic concepts and solve simple exercises."
            )

        elif experience_level == "Intermediate":
            learning_task = (
                f"Strengthen your {skill} knowledge "
                "and solve practical problems."
            )

        else:
            learning_task = (
                f"Master advanced {skill} concepts, "
                "build complex applications and optimize your work."
            )

        project = SKILL_PROJECTS.get(
            skill,
            f"Build a practical project using {skill}."
        )

        resource = SKILL_RESOURCES.get(
            skill,
            "Search for the official documentation and beginner tutorials."
        )

        recommendations.append({
            "skill": skill,
            "career_relevance": relevance,
            "learning_level": experience_level,
            "learning_task": learning_task,
            "project": project,
            "resource": resource
        })

    return recommendations


import re

SKILL_ALIASES = {
    "Python": ["python", "python programming"],
    "Java": ["java", "java programming"],
    "C": ["c language", "programming in c"],
    "C++": ["c++", "cpp"],
    "SQL": ["sql", "structured query language"],
    "HTML": ["html"],
    "CSS": ["css"],
    "JavaScript": ["javascript", "js"],
    "React": ["react", "react.js"],
    "Node.js": ["node.js", "nodejs"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],
    "Data Science": ["data science"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Flask": ["flask"],
    "Django": ["django"],
    "Streamlit": ["streamlit"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Data Structures": ["data structures", "dsa"],
    "Algorithms": ["algorithms"],
    "DBMS": ["dbms", "database management system"],
    "Operating Systems": ["operating systems", "os"],
    "Computer Networks": ["computer networks", "cn"]
}


def contains_skill(text, keyword):
    text = text.lower().replace("’", "'")
    keyword = keyword.lower()

    if keyword == "c":
        return bool(
            re.search(r"(?<![a-z0-9])c(?![a-z0-9+#])", text)
        )

    pattern = (
        r"(?<![a-z0-9])"
        + re.escape(keyword)
        + r"(?![a-z0-9])"
    )

    return bool(re.search(pattern, text))


def extract_skills(text):
    detected_skills = []

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            if contains_skill(text, alias):
                detected_skills.append(skill)
                break

    return detected_skills


def extract_job_skills(job_description):
    return extract_skills(job_description)

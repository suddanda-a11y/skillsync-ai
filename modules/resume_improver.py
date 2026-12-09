
import re


# ==================================================
# RESUME SECTION DETECTION
# ==================================================

RESUME_SECTIONS = {
    "Education": [
        "education", "academic background", "qualification"
    ],
    "Projects": [
        "projects", "academic projects", "personal projects"
    ],
    "Experience": [
        "experience", "work experience", "internship",
        "professional experience"
    ],
    "Skills": [
        "skills", "technical skills", "technical expertise"
    ],
    "Certifications": [
        "certifications", "certificates", "courses"
    ],
    "Achievements": [
        "achievements", "awards", "accomplishments"
    ]
}


def detect_resume_sections(resume_text):

    text = resume_text.lower()

    detected_sections = []
    missing_sections = []

    for section, keywords in RESUME_SECTIONS.items():

        found = any(
            re.search(
                r"(?<![a-z0-9])"
                + re.escape(keyword)
                + r"(?![a-z0-9])",
                text
            )
            for keyword in keywords
        )

        if found:
            detected_sections.append(section)
        else:
            missing_sections.append(section)

    return detected_sections, missing_sections


# ==================================================
# ACHIEVEMENT ANALYSIS
# ==================================================

def analyze_achievements(resume_text):

    numbers = re.findall(
        r"\b\d+(?:\.\d+)?%?\b",
        resume_text
    )

    action_verbs = [
        "developed", "designed", "implemented",
        "created", "built", "managed", "improved",
        "optimized", "analyzed", "automated",
        "led", "reduced", "increased",
        "engineered", "launched", "delivered",
        "streamlined", "integrated", "deployed"
    ]

    text = resume_text.lower()

    detected_verbs = [
        verb for verb in action_verbs
        if re.search(r"\b" + re.escape(verb) + r"\b", text)
    ]

    suggestions = []

    if not numbers:
        suggestions.append(
            "Add measurable results such as percentages, "
            "time saved, or number of users where accurate."
        )

    if len(detected_verbs) < 3:
        suggestions.append(
            "Use strong action verbs such as Developed, "
            "Implemented, Designed and Optimized."
        )

    if not suggestions:
        suggestions.append(
            "Good! Your resume includes measurable details "
            "and action verbs. Verify that all claims are accurate."
        )

    return {
        "numbers_found": len(numbers),
        "action_verbs_found": detected_verbs,
        "suggestions": suggestions
    }


# ==================================================
# ACTION VERB SUGGESTIONS
# ==================================================

def get_action_verb_suggestions():

    return {
        "Made": "Developed / Created / Built",
        "Did": "Executed / Implemented / Performed",
        "Worked on": "Designed / Contributed to / Developed",
        "Helped": "Assisted / Supported / Collaborated",
        "Used": "Applied / Utilized / Integrated",
        "Improved": "Optimized / Enhanced / Streamlined",
        "Handled": "Managed / Coordinated / Administered",
        "Responsible for": "Managed / Led / Executed",
        "Participated in": "Contributed to / Collaborated on",
        "Worked with": "Collaborated with / Integrated"
    }


# ==================================================
# WEAK PHRASE DETECTION
# ==================================================

WEAK_PHRASES = [
    "responsible for",
    "worked on",
    "helped with",
    "good at",
    "hard working",
    "team player",
    "did work",
    "involved in",
    "tasked with"
]


def detect_weak_phrases(resume_text):

    text = resume_text.lower()
    detected = []

    for phrase in WEAK_PHRASES:

        if re.search(
            r"\b" + re.escape(phrase) + r"\b",
            text
        ):
            detected.append(phrase)

    return detected


# ==================================================
# ATS FRIENDLINESS ANALYSIS
# ==================================================

def analyze_ats_friendliness(resume_text):

    checks = {
        "Resume contains readable text": bool(resume_text.strip()),
        "Resume has an email address": bool(
            re.search(
                r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
                resume_text
            )
        ),
        "Resume has a phone number": bool(
            re.search(r"\b(?:\+?\d[\d\s()-]{7,}\d)\b", resume_text)
        ),
        "Resume includes section headings": bool(
            re.search(
                r"\b(education|skills|projects|experience)\b",
                resume_text,
                re.IGNORECASE
            )
        ),
        "Resume includes technical keywords": bool(
            re.search(
                r"\b(python|java|sql|html|css|javascript|"
                r"machine learning|data structures)\b",
                resume_text,
                re.IGNORECASE
            )
        ),
        "Resume includes measurable information": bool(
            re.search(r"\b\d+(?:\.\d+)?%?\b", resume_text)
        )
    }

    passed = sum(checks.values())
    total = len(checks)

    score = round((passed / total) * 100, 2)

    return {
        "checks": checks,
        "passed": passed,
        "total": total,
        "score": score
    }


# ==================================================
# RESUME IMPROVEMENT CHECKLIST
# ==================================================

def generate_improvement_checklist(
    missing_sections,
    achievement_analysis
):

    checklist = []

    for section in missing_sections:

        checklist.append(
            f"Add a clearly labeled {section} section if relevant."
        )

    checklist.extend(
        achievement_analysis["suggestions"]
    )

    checklist.extend([
        "Use consistent headings and formatting.",
        "Check spelling and grammar.",
        "Keep technical skills relevant to the target job.",
        "Add project descriptions explaining your contribution.",
        "Include GitHub or portfolio links if available.",
        "Use clear and concise bullet points.",
        "Avoid unnecessary personal information."
    ])

    return checklist


# ==================================================
# RESUME IMPROVEMENT SCORE
# ==================================================

def calculate_resume_improvement_score(resume_text):

    if not resume_text or not resume_text.strip():
        return 0

    detected, missing = detect_resume_sections(resume_text)

    achievement = analyze_achievements(resume_text)

    ats = analyze_ats_friendliness(resume_text)

    weak_phrases = detect_weak_phrases(resume_text)

    section_score = (
        len(detected) / len(RESUME_SECTIONS)
    ) * 30

    achievement_score = 20

    if achievement["numbers_found"] == 0:
        achievement_score -= 10

    if len(achievement["action_verbs_found"]) < 3:
        achievement_score -= 10

    ats_score = (ats["score"] / 100) * 30

    language_score = max(
        0,
        20 - (len(weak_phrases) * 4)
    )

    final_score = (
        section_score
        + achievement_score
        + ats_score
        + language_score
    )

    return round(min(final_score, 100), 2)

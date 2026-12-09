
# modules/resume_bullet_generator.py

import re


ACTION_VERBS = {
    "made": "Developed",
    "did": "Implemented",
    "worked on": "Contributed to",
    "helped": "Collaborated on",
    "used": "Applied",
    "handled": "Managed",
    "created": "Designed",
    "improved": "Enhanced",
    "built": "Engineered",
    "managed": "Led"
}


def improve_resume_bullet(original_text):

    if not original_text or not original_text.strip():
        raise ValueError("Please enter a resume statement.")

    improved_text = original_text.strip()

    # Replace weak action phrases
    for weak_verb, strong_verb in ACTION_VERBS.items():

        pattern = r"\b" + re.escape(weak_verb) + r"\b"

        improved_text = re.sub(
            pattern,
            strong_verb,
            improved_text,
            count=1,
            flags=re.IGNORECASE
        )

    # Remove unnecessary spaces
    improved_text = re.sub(
        r"\s+",
        " ",
        improved_text
    )

    # Capitalize the first character
    improved_text = improved_text[0].upper() + improved_text[1:]

    # Add a full stop if missing
    if improved_text[-1] not in ".!?":
        improved_text += "."

    # Check for measurable achievements
    has_numbers = bool(
        re.search(r"\b\d+(?:\.\d+)?%?\b", improved_text)
    )

    suggestions = []

    if not has_numbers:
        suggestions.append(
            "Add accurate measurable results, such as "
            "percentage improvement, processing time, "
            "or number of users."
        )

    if len(improved_text.split()) < 8:
        suggestions.append(
            "Add more details about your contribution, "
            "tools used, and outcome."
        )

    if not suggestions:
        suggestions.append(
            "Review the statement to ensure every achievement "
            "is accurate and clearly explained."
        )

    return {
        "original_text": original_text,
        "improved_text": improved_text,
        "has_measurable_result": has_numbers,
        "suggestions": suggestions
    }


def compare_resume_bullets(original_text):

    result = improve_resume_bullet(original_text)

    return {
        "original": result["original_text"],
        "improved": result["improved_text"],
        "suggestions": result["suggestions"]
    }

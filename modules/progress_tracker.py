
import json
import os

PROGRESS_FILE = "output/learning_progress.json"


def load_progress():
    """Load saved learning progress."""

    os.makedirs("output", exist_ok=True)

    if not os.path.exists(PROGRESS_FILE):
        return {}

    try:
        with open(PROGRESS_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_progress(progress):
    """Save learning progress."""

    os.makedirs("output", exist_ok=True)

    with open(PROGRESS_FILE, "w") as file:
        json.dump(progress, file, indent=4)


def calculate_progress(progress):
    """Calculate completed learning tasks percentage."""

    if not progress:
        return 0

    total_tasks = len(progress)
    completed_tasks = sum(progress.values())

    return round((completed_tasks / total_tasks) * 100, 2)

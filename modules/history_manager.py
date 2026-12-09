
import sqlite3
import json
import os
from datetime import datetime

DATABASE_PATH = "output/skillsync_history.db"


def get_connection():

    os.makedirs("output", exist_ok=True)

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target_role TEXT,
            experience_level TEXT,
            match_score REAL,
            semantic_score REAL,
            skill_coverage REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(results):

    gap = results.get("skill_gap_results", {})

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO analysis_history (
            target_role,
            experience_level,
            match_score,
            semantic_score,
            skill_coverage,
            matched_skills,
            missing_skills,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        results.get("target_role", ""),
        results.get("experience_level", ""),
        results.get("tfidf_score", 0),
        results.get("semantic_score"),
        gap.get("coverage_percentage", 0),
        json.dumps(gap.get("matched_skills", [])),
        json.dumps(gap.get("missing_skills", [])),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_analysis_history():

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM analysis_history
        ORDER BY id DESC
    """)

    records = [dict(row) for row in cursor.fetchall()]

    connection.close()

    for record in records:
        record["matched_skills"] = json.loads(
            record["matched_skills"] or "[]"
        )
        record["missing_skills"] = json.loads(
            record["missing_skills"] or "[]"
        )

    return records


def delete_analysis(record_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM analysis_history WHERE id = ?",
        (record_id,)
    )

    connection.commit()
    connection.close()


def clear_analysis_history():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM analysis_history")

    connection.commit()
    connection.close()

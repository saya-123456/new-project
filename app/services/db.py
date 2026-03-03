import sqlite3
from typing import Any, Dict


def init_db(database_path: str) -> None:
    with sqlite3.connect(database_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                cgpa REAL NOT NULL,
                skills TEXT NOT NULL,
                interests TEXT NOT NULL,
                career_preference TEXT,
                recommended_cluster TEXT NOT NULL,
                match_score REAL NOT NULL,
                cluster_scores TEXT NOT NULL,
                missing_skills TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def save_profile(database_path: str, payload: Dict[str, Any]) -> None:
    with sqlite3.connect(database_path) as conn:
        conn.execute(
            """
            INSERT INTO student_profiles (
                name,
                department,
                cgpa,
                skills,
                interests,
                career_preference,
                recommended_cluster,
                match_score,
                cluster_scores,
                missing_skills
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload["name"],
                payload["department"],
                payload["cgpa"],
                payload["skills"],
                payload["interests"],
                payload.get("career_preference"),
                payload["recommended_cluster"],
                payload["match_score"],
                payload["cluster_scores"],
                payload["missing_skills"],
            ),
        )

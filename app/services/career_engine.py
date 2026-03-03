from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Set


CAREER_CLUSTERS: Dict[str, List[str]] = {
    "Data Analyst": ["sql", "power bi", "tableau", "statistics", "excel"],
    "Software Developer": ["dsa", "oops", "java", "c++", "system design"],
    "UI/UX Designer": ["figma", "wireframe", "prototyping", "ux research", "visual design"],
    "Digital Marketer": ["seo", "social media marketing", "google ads", "content marketing", "analytics"],
    "ML Engineer": ["machine learning", "tensorflow", "pytorch", "deep learning", "data modeling"],
}

COURSE_SUGGESTIONS: Dict[str, Dict[str, List[str]]] = {
    "Data Analyst": {
        "courses": [
            "Coursera: Google Data Analytics Professional Certificate",
            "NPTEL: Data Analytics with Python",
            "YouTube: Alex The Analyst SQL + Power BI Playlist",
        ],
        "internships": ["Business Intelligence Intern", "Data Reporting Intern", "Analytics Intern"],
    },
    "Software Developer": {
        "courses": [
            "Coursera: Data Structures and Algorithms Specialization",
            "NPTEL: Programming in Java",
            "YouTube: System Design by Gaurav Sen",
        ],
        "internships": ["Backend Developer Intern", "Full Stack Developer Intern", "Application Developer Intern"],
    },
    "UI/UX Designer": {
        "courses": [
            "Coursera: Google UX Design Certificate",
            "NPTEL: Design Thinking",
            "YouTube: Figma UI/UX Crash Course",
        ],
        "internships": ["UX Design Intern", "Product Design Intern", "Interaction Design Intern"],
    },
    "Digital Marketer": {
        "courses": [
            "Coursera: Digital Marketing Specialization",
            "NPTEL: Digital Marketing",
            "YouTube: Neil Patel SEO & Growth Channel",
        ],
        "internships": ["Performance Marketing Intern", "SEO Intern", "Content Marketing Intern"],
    },
    "ML Engineer": {
        "courses": [
            "Coursera: Deep Learning Specialization",
            "NPTEL: Machine Learning",
            "YouTube: PyTorch and TensorFlow Full Courses",
        ],
        "internships": ["Machine Learning Intern", "AI Research Intern", "Data Science Intern"],
    },
    "General Technology Explorer": {
        "courses": [
            "Coursera: Career Success Specialization",
            "NPTEL: Soft Skills and Personality",
            "YouTube: FreeCodeCamp Career Exploration Talks",
        ],
        "internships": ["Technical Support Intern", "Operations Intern", "Generalist Tech Intern"],
    },
}


@dataclass
class CareerResult:
    cluster: str
    cluster_scores: Dict[str, float]
    match_score: float
    required_skills: List[str]
    missing_skills: List[str]


def normalize_skills(raw_skills: str) -> Set[str]:
    return {skill.strip().lower() for skill in raw_skills.split(",") if skill.strip()}


def determine_career_cluster(user_skills: Set[str]) -> CareerResult:
    cluster_scores: Dict[str, float] = {}

    # Normalized weighted scoring avoids bias by dividing matched skills
    # by each cluster's total required skills.
    for cluster, required_skills in CAREER_CLUSTERS.items():
        required_set = set(required_skills)
        matched = user_skills.intersection(required_set)
        score = len(matched) / len(required_set)
        cluster_scores[cluster] = score
        print(
            f"[DEBUG] Cluster={cluster} | matched={sorted(matched)} "
            f"| required={len(required_set)} | score={score:.2f}"
        )

    best_cluster = max(cluster_scores, key=cluster_scores.get)
    best_score = cluster_scores[best_cluster]

    if best_score <= 0.20:
        return CareerResult(
            cluster="General Technology Explorer",
            cluster_scores=cluster_scores,
            match_score=best_score,
            required_skills=[],
            missing_skills=[],
        )

    required = CAREER_CLUSTERS[best_cluster]
    missing = sorted(set(required) - user_skills)

    return CareerResult(
        cluster=best_cluster,
        cluster_scores=cluster_scores,
        match_score=best_score,
        required_skills=required,
        missing_skills=missing,
    )


def get_suggestions(cluster: str) -> Dict[str, List[str]]:
    return COURSE_SUGGESTIONS.get(cluster, COURSE_SUGGESTIONS["General Technology Explorer"])


def build_roadmap(missing_skills: List[str]) -> List[Dict[str, str]]:
    month_1_focus = ", ".join(missing_skills[:3]) if missing_skills else "core fundamentals"
    month_2_focus = ", ".join(missing_skills[3:]) if len(missing_skills) > 3 else "portfolio projects"

    roadmap = [
        {"month": "Month 1", "goal": f"Learn core missing skills: {month_1_focus}."},
        {"month": "Month 2", "goal": "Build 1 guided project and 1 independent project."},
        {
            "month": "Month 3",
            "goal": f"Strengthen advanced topics: {month_2_focus}. Complete project documentation.",
        },
        {"month": "Month 4", "goal": "Contribute to GitHub/portfolio and request mentor feedback."},
        {"month": "Month 5", "goal": "Apply for internships aligned with your target domain."},
        {"month": "Month 6", "goal": "Mock interviews, resume refinement, and final application sprint."},
    ]
    return roadmap

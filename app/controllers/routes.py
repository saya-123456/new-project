import json

from flask import Blueprint, current_app, redirect, render_template, request, session, url_for

from app.services.career_engine import build_roadmap, determine_career_cluster, get_suggestions, normalize_skills
from app.services.db import save_profile

advisor_bp = Blueprint("advisor", __name__)


@advisor_bp.route("/", methods=["GET", "POST"])
def profile_input():
    if request.method == "POST":
        form_data = {
            "name": request.form["name"].strip(),
            "department": request.form["department"].strip(),
            "cgpa": float(request.form["cgpa"]),
            "skills": request.form["skills"].strip(),
            "interests": request.form["interests"].strip(),
            "career_preference": request.form.get("career_preference", "").strip() or None,
        }

        normalized_skills = normalize_skills(form_data["skills"])
        career_result = determine_career_cluster(normalized_skills)

        session["student_profile"] = form_data
        session["normalized_skills"] = sorted(normalized_skills)
        session["career_result"] = {
            "cluster": career_result.cluster,
            "cluster_scores": career_result.cluster_scores,
            "match_score": career_result.match_score,
            "required_skills": career_result.required_skills,
            "missing_skills": career_result.missing_skills,
        }

        save_profile(
            current_app.config["DATABASE"],
            {
                **form_data,
                "recommended_cluster": career_result.cluster,
                "match_score": career_result.match_score,
                "cluster_scores": json.dumps(career_result.cluster_scores),
                "missing_skills": json.dumps(career_result.missing_skills),
            },
        )

        return redirect(url_for("advisor.recommendation"))

    return render_template("profile_input.html")


@advisor_bp.route("/recommendation")
def recommendation():
    profile = session.get("student_profile")
    result = session.get("career_result")
    if not profile or not result:
        return redirect(url_for("advisor.profile_input"))
    return render_template("career_recommendation.html", profile=profile, result=result)


@advisor_bp.route("/skill-gap")
def skill_gap():
    profile = session.get("student_profile")
    result = session.get("career_result")
    normalized_skills = session.get("normalized_skills", [])
    if not profile or not result:
        return redirect(url_for("advisor.profile_input"))

    return render_template(
        "skill_gap.html",
        profile=profile,
        result=result,
        user_skills=normalized_skills,
    )


@advisor_bp.route("/recommendations")
def recommendations():
    result = session.get("career_result")
    if not result:
        return redirect(url_for("advisor.profile_input"))

    suggestion_data = get_suggestions(result["cluster"])
    return render_template("recommendations.html", result=result, suggestions=suggestion_data)


@advisor_bp.route("/roadmap")
def roadmap():
    result = session.get("career_result")
    if not result:
        return redirect(url_for("advisor.profile_input"))

    roadmap_steps = build_roadmap(result.get("missing_skills", []))
    return render_template("roadmap.html", result=result, roadmap_steps=roadmap_steps)

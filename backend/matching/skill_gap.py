def analyze_skill_gap(
    cv_skills: list[str],
    job_skills: list[str]
) -> dict:

    cv_skills_normalized = {
        skill.strip().lower()
        for skill in cv_skills
    }

    job_skills_normalized = {
        skill.strip().lower()
        for skill in job_skills
    }

    matched_skills = (
        cv_skills_normalized.intersection(
            job_skills_normalized
        )
    )

    missing_skills = (
        job_skills_normalized.difference(
            cv_skills_normalized
        )
    )

    return {
        "matched_skills": sorted(matched_skills),
        "skill_gaps": sorted(missing_skills),
        "total_required_skills": len(job_skills_normalized),
        "total_matched_skills": len(matched_skills),
        "total_skill_gaps": len(missing_skills)
    }


if __name__ == "__main__":

    cv_skills = [
        "Python",
        "FastAPI",
        "SQL",
        "PyTorch"
    ]

    job_skills = [
        "Python",
        "FastAPI",
        "SQL",
        "Docker",
        "Kubernetes"
    ]

    result = analyze_skill_gap(
        cv_skills,
        job_skills
    )

    print(result)
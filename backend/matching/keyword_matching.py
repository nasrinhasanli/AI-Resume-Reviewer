def normalize_skill(skill: str) -> str:
    return skill.strip().lower()


def keyword_match(
    cv_skills: list[str],
    job_skills: list[str]
) -> dict:

    cv_normalized = {
        normalize_skill(skill)
        for skill in cv_skills
    }

    job_normalized = {
        normalize_skill(skill)
        for skill in job_skills
    }

    matched_skills = cv_normalized.intersection(job_normalized)

    missing_skills = job_normalized.difference(cv_normalized)

    extra_skills = cv_normalized.difference(job_normalized)

    if len(job_normalized) == 0:
        match_score = 0.0
    else:
        match_score = (
            len(matched_skills) / len(job_normalized)
        ) * 100

    return {
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "extra_skills": sorted(extra_skills),
        "keyword_match_score": round(match_score, 2)
    }


if __name__ == "__main__":

    cv_skills = [
        "Python",
        "FastAPI",
        "PyTorch",
        "SQL"
    ]

    job_skills = [
        "Python",
        "FastAPI",
        "Docker",
        "SQL"
    ]

    result = keyword_match(
        cv_skills,
        job_skills
    )

    print(result)
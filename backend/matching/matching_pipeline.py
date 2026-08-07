from .keyword_matching import keyword_match
from .semantic_matching import semantic_match
from .match_score import calculate_overall_match
from .skill_gap import analyze_skill_gap
from backend.ai_analysis.gemini_client import generate_ai_report


def run_matching_pipeline(
    cv_skills: list[str],
    job_skills: list[str]
) -> dict:

    keyword_result = keyword_match(
        cv_skills,
        job_skills
    )

    semantic_result = semantic_match(
        cv_skills,
        job_skills
    )

    score_result = calculate_overall_match(
        keyword_result["keyword_match_score"],
        semantic_result["semantic_match_score"]
    )

    skill_gap_result = analyze_skill_gap(
        cv_skills,
        job_skills
    )

    ai_report = generate_ai_report(
        overall_score=score_result["overall_match_score"],
        matched_skills=skill_gap_result["matched_skills"],
        skill_gaps=skill_gap_result["skill_gaps"]
    )

    return {
        "keyword_matching": keyword_result,
        "semantic_matching": semantic_result,
        "overall_score": score_result,
        "skill_gap": skill_gap_result,
        "ai_report": ai_report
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

    result = run_matching_pipeline(
        cv_skills,
        job_skills
    )

    print(result)
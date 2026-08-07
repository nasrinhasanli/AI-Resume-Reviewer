from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_match(
    cv_skills: list[str],
    job_skills: list[str]
) -> dict:

    if not cv_skills or not job_skills:
        return {
            "semantic_match_score": 0.0,
            "matched_skills": [],
            "similarities": {}
        }

    cv_embeddings = model.encode(cv_skills)
    job_embeddings = model.encode(job_skills)

    similarities = cosine_similarity(
        job_embeddings,
        cv_embeddings
    )

    matched_skills = []
    similarity_results = {}

    for i, job_skill in enumerate(job_skills):
        best_index = similarities[i].argmax()
        best_score = similarities[i][best_index]

        similarity_results[job_skill] = {
            "cv_skill": cv_skills[best_index],
            "similarity": round(float(best_score), 4)
        }

        if best_score >= 0.5:
            matched_skills.append(job_skill)

    semantic_score = (
        len(matched_skills) / len(job_skills)
    ) * 100

    return {
        "semantic_match_score": round(semantic_score, 2),
        "matched_skills": matched_skills,
        "similarities": similarity_results
    }


if __name__ == "__main__":

    cv_skills = [
        "Python programming",
        "FastAPI",
        "Machine Learning",
        "SQL database"
    ]

    job_skills = [
        "Python development",
        "FastAPI framework",
        "Machine Learning",
        "SQL"
    ]

    result = semantic_match(
        cv_skills,
        job_skills
    )

    print(result)
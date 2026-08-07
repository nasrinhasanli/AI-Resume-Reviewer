def calculate_overall_match(
    keyword_score: float,
    semantic_score: float
) -> dict:

    overall_score = (
        keyword_score * 0.4
        + semantic_score * 0.6
    )

    return {
        "keyword_match_score": round(keyword_score, 2),
        "semantic_match_score": round(semantic_score, 2),
        "overall_match_score": round(overall_score, 2)
    }


if __name__ == "__main__":

    keyword_score = 75.0
    semantic_score = 100.0

    result = calculate_overall_match(
        keyword_score,
        semantic_score
    )

    print(result)
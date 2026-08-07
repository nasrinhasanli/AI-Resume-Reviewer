import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def generate_ai_report(
    overall_score: float,
    matched_skills: list[str],
    skill_gaps: list[str]
) -> str:

    prompt = f"""
You are an AI Resume Reviewer.

Analyze the candidate based on the following information.

Overall Match Score: {overall_score}%

Matched Skills:
{matched_skills}

Skill Gaps:
{skill_gaps}

Generate a concise recruitment report with these sections:

Strengths:
Weaknesses:
Recommendations:
Readiness:

Be specific and base the report only on the provided information.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":

    result = generate_ai_report(
        overall_score=75.0,
        matched_skills=[
            "Python",
            "FastAPI",
            "SQL"
        ],
        skill_gaps=[
            "Docker"
        ]
    )

    print(result)
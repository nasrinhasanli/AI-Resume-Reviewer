import re


SECTION_NAMES = {
    "skills": [
        "skills",
        "technical skills",
        "core skills",
        "technologies"
    ],

    "education": [
        "education",
        "academic background",
        "academic history"
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment history"
    ],

    "projects": [
        "projects",
        "academic projects",
        "personal projects"
    ],

    "languages": [
        "languages",
        "language"
    ],

    "certificates": [
        "certificates",
        "certifications",
        "licenses & certifications"
    ]
}


def clean_text(text: str):
    text = text.replace("\r", "\n")

    text = re.sub(r"\n+", "\n", text)

    return text.strip()


def detect_section(line: str):
    cleaned_line = line.lower().strip().strip(":")

    for section_name, possible_titles in SECTION_NAMES.items():

        if cleaned_line in possible_titles:
            return section_name

    return None


def extract_sections(text: str):

    text = clean_text(text)

    sections = {
        "skills": [],
        "education": [],
        "experience": [],
        "projects": [],
        "languages": [],
        "certificates": []
    }

    current_section = None

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        detected_section = detect_section(line)

        if detected_section:
            current_section = detected_section
            continue

        if current_section:
            sections[current_section].append(line)

    return sections


def extract_skills(skill_lines):

    skills = []

    for line in skill_lines:

        parts = re.split(r"[,;|•]", line)

        for part in parts:

            skill = part.strip(" -")

            if skill and skill not in skills:
                skills.append(skill)

    return skills


def extract_languages(language_lines):

    languages = []

    for line in language_lines:

        parts = re.split(r"[,;|•]", line)

        for part in parts:

            language = part.strip(" -")

            if language and language not in languages:
                languages.append(language)

    return languages


def extract_resume(text: str):

    sections = extract_sections(text)

    result = {
        "skills": extract_skills(sections["skills"]),
        "education": sections["education"],
        "experience": sections["experience"],
        "projects": sections["projects"],
        "languages": extract_languages(sections["languages"]),
        "certificates": sections["certificates"]
    }

    return result
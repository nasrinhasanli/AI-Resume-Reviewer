import re


KNOWN_SKILLS = [
    "Python",
    "Java",
    "C++",
    "C",
    "SQL",
    "FastAPI",
    "Flask",
    "Django",
    "React",
    "JavaScript",
    "TypeScript",
    "HTML",
    "CSS",
    "Docker",
    "Git",
    "GitHub",
    "Linux",
    "AWS",
    "Azure",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Pandas",
    "NumPy",
    "Excel",
    "Power BI",
    "Tableau",
    "MS Office",
    "Adobe Photoshop"
]


LANGUAGES = [
    "English",
    "Spanish",
    "French",
    "German",
    "Italian",
    "Russian",
    "Azerbaijani",
    "Turkish",
    "Arabic"
]


EDUCATION_KEYWORDS = [
    "university",
    "school",
    "college",
    "academy",
    "bsc",
    "msc",
    "bachelor",
    "master",
    "phd",
    "degree"
]


EXPERIENCE_KEYWORDS = [
    "assistant",
    "intern",
    "engineer",
    "developer",
    "manager",
    "analyst",
    "specialist",
    "consultant",
    "designer",
    "officer",
    "administrator"
]


CERTIFICATE_KEYWORDS = [
    "certificate",
    "certification",
    "certified",
    "ielts",
    "toefl",
    "pmp",
    "capm"
]


def clean_text(text: str):
    text = text.replace("\r", "\n")
    text = re.sub(r"\n+", "\n", text)
    return text.strip()


def extract_skills(text: str):
    found_skills = []

    for skill in KNOWN_SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def extract_languages(text: str):
    found_languages = []

    for language in LANGUAGES:
        if language.lower() in text.lower():
            found_languages.append(language)

    return found_languages


def extract_education(lines):
    education = []

    for i, line in enumerate(lines):
        lower_line = line.lower()

        if any(keyword in lower_line for keyword in EDUCATION_KEYWORDS):

            if line not in education:
                education.append(line)

            # Sonrakı sətri də əlavə edirik
            if i + 1 < len(lines):
                next_line = lines[i + 1].strip()

                if next_line and next_line not in education:
                    education.append(next_line)

    return education


def extract_experience(lines):
    experience = []

    for i, line in enumerate(lines):
        lower_line = line.lower()

        if any(keyword in lower_line for keyword in EXPERIENCE_KEYWORDS):

            # Əvvəlki sətr şirkət adı ola bilər
            if i > 0:
                previous_line = lines[i - 1].strip()

                if previous_line and previous_line not in experience:
                    experience.append(previous_line)

            if line not in experience:
                experience.append(line)

    return experience


def extract_certificates(lines):
    certificates = []

    for line in lines:
        lower_line = line.lower()

        if any(keyword in lower_line for keyword in CERTIFICATE_KEYWORDS):
            certificates.append(line)

    return certificates


def extract_projects(lines):
    projects = []

    project_started = False

    for line in lines:
        lower_line = line.lower().strip()

        if lower_line in [
            "projects",
            "project",
            "personal projects",
            "academic projects"
        ]:
            project_started = True
            continue

        if project_started:
            if lower_line in [
                "education",
                "experience",
                "skills",
                "languages",
                "certificates"
            ]:
                break

            projects.append(line)

    return projects


def extract_resume(text: str):

    text = clean_text(text)

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    return {
        "skills": extract_skills(text),
        "education": extract_education(lines),
        "experience": extract_experience(lines),
        "projects": extract_projects(lines),
        "languages": extract_languages(text),
        "certificates": extract_certificates(lines)
    }
SKILL_MAP = {
    "python": "Python",
    "sql": "SQL",
    "fastapi": "FastAPI",
    "docker": "Docker",
    "git": "Git",
    "pandas": "Pandas",
    "numpy": "NumPy",
    "javascript": "JavaScript",
    "typescript": "TypeScript",
}

def normalize_skills(skills):
    if not skills:
        return []

    if isinstance(skills, str):
        skills = skills.split(",")

    normalized = []

    for skill in skills:
        key = skill.strip().lower()

        if key:
            normalized.append(SKILL_MAP.get(key, skill.strip()))

    return sorted(set(normalized))
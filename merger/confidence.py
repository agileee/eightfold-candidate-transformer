def calculate_confidence(csv_candidate, resume_candidate):
    score = 0

    csv_name = csv_candidate.get("full_name", "").lower()
    resume_name = resume_candidate.get("full_name", "").lower()
    csv_words = set(csv_name.split())
    resume_words = set(resume_name.split())

    if csv_words and resume_words:
        overlap = len(csv_words & resume_words)
        total = len(csv_words | resume_words)

        score += 0.2 * (overlap / total)
            
    if (
        csv_candidate.get("email")
        ==
        resume_candidate.get("email")
    ):
        score += 0.2
    if (
        csv_candidate.get("phone")
        ==
        resume_candidate.get("phone")
    ):
        score += 0.2

    if (
        csv_candidate.get("location")
        ==
        resume_candidate.get("location")
    ):
        score += 0.2
        
    csv_skills = csv_candidate.get("skills", [])

    if isinstance(csv_skills, str):
        csv_skills = [
            s.strip()
            for s in csv_skills.split(",")
        ]

    resume_skills = resume_candidate.get("skills", [])

    if (
        set(csv_skills)
        &
        set(resume_skills)
    ):
        score += 0.2

    return round(score, 2)
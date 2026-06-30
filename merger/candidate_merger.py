from models.candidate import Candidate
from merger.confidence import calculate_confidence

def merge_candidates(csv_candidate, resume_candidate, config):

    merged = Candidate()
    # --------------------------
    # Name
    # --------------------------
    csv_name = csv_candidate.get("full_name")
    resume_name = resume_candidate.get("full_name")
    if csv_name and resume_name:
        if len(resume_name) > len(csv_name):
            merged.full_name = resume_name
        else:
            merged.full_name = csv_name
    else:
        merged.full_name = csv_name or resume_name
    # --------------------------
    # Email
    # --------------------------
    emails = set()
    if csv_candidate.get("email"):
        emails.add(csv_candidate["email"])
    if resume_candidate.get("email"):
        emails.add(resume_candidate["email"])
    merged.emails = list(emails)
    # --------------------------
    # Phone
    # --------------------------
    phones = set()
    if csv_candidate.get("phone"):
        phones.add(csv_candidate["phone"])
    if resume_candidate.get("phone"):
        phones.add(resume_candidate["phone"])
    merged.phones = list(phones)
    # --------------------------
    # Location
    # --------------------------
    merged.location = (resume_candidate.get("location") or csv_candidate.get("location"))
    # --------------------------
    # Skills
    # --------------------------
    skills = set()
    csv_skills = csv_candidate.get("skills", [])
    if isinstance(csv_skills, str):
        csv_skills = [
            s.strip()
            for s in csv_skills.split(",")
        ]
    skills.update(csv_skills)
    skills.update(
        resume_candidate.get("skills", [])
    )
    merged.skills = sorted(list(skills))
    # --------------------------
    # Provenance
    # --------------------------
    provenance = {}

    if csv_name and resume_name:
        if len(resume_name) > len(csv_name):
            provenance["full_name"] = "resume"
        else:
            provenance["full_name"] = "csv"
    elif csv_name:
        provenance["full_name"] = "csv"
    elif resume_name:
        provenance["full_name"] = "resume"

    provenance["emails"] = []
    if csv_candidate.get("email"):
        provenance["emails"].append("csv")
    if resume_candidate.get("email"):
        provenance["emails"].append("resume")

    provenance["phones"] = []
    if csv_candidate.get("phone"):
        provenance["phones"].append("csv")
    if resume_candidate.get("phone"):
        provenance["phones"].append("resume")

    skill_sources = {}
    csv_skills = csv_candidate.get("skills", [])
    if isinstance(csv_skills, str):
        csv_skills = [
            s.strip()
            for s in csv_skills.split(",")
        ]
    for skill in csv_skills:
        skill_sources.setdefault(skill, []).append("csv")
    for skill in resume_candidate.get("skills", []):
        skill_sources.setdefault(skill, []).append("resume")
    provenance["skills"] = skill_sources
    
    if config["include_provenance"]:
        merged.provenance = provenance
    # --------------------------
    # Confidence
    # --------------------------
    if config["include_confidence"]:
        merged.overall_confidence = calculate_confidence(
            csv_candidate,
            resume_candidate
        )

    return merged
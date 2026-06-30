from normalizer.phone_normalizer import normalize_phone
from normalizer.email_normalizer import normalize_email
from normalizer.location_normalizer import normalize_location
from normalizer.skills_normalizer import normalize_skills


def normalize_candidate(candidate, config):
    # Phone
    if config.get("normalize_phone") and "phone" in candidate:
        candidate["phone"] = normalize_phone(candidate["phone"])

    # Email
    if config.get("normalize_email") and "email" in candidate:
        candidate["email"] = normalize_email(candidate["email"])

    # Location
    if config.get("normalize_location") and "location" in candidate:
        candidate["location"] = normalize_location(candidate["location"])

    # Skills
    if config.get("normalize_skills") and "skills" in candidate:
        candidate["skills"] = normalize_skills(candidate["skills"])

    return candidate


import re

def validate_candidate(candidate,config):

    errors = []
    # Email Validation
    if config.get("normalize_email"):
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    else:
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    for email in candidate.emails:
        if not re.match(
            pattern,
            email
        ):
            errors.append(
                f"Invalid Email : {email}"
            )

    # Phone Validation
    if config.get("normalize_phone"):
        pattern = r"^\+\d{12}$"
    else:
        pattern = r"^(\+\d{2}\s?\d{10}|\d{10})$"
    for phone in candidate.phones:
        if not re.match(
            pattern,
            phone
        ):
            errors.append(
                f"Invalid Phone : {phone}"
            )

    return errors
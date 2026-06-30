import re

def validate_candidate(candidate):

    errors = []
    # Email Validation
    for email in candidate.emails:
        if not re.match(
            r"^[\w\.-]+@[\w\.-]+\.\w+$",
            email
        ):
            errors.append(
                f"Invalid Email : {email}"
            )

    # Phone Validation
    for phone in candidate.phones:
        if not re.match(
            r"^\+\d{12}$",
            phone
        ):
            errors.append(
                f"Invalid Phone : {phone}"
            )

    return errors
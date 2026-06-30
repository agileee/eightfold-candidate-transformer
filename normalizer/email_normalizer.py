def normalize_email(email):

    if not email:
        return None
    email = email.replace(" ", "")
    return email.strip().lower()
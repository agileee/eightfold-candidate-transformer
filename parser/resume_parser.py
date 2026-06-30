import re

def parse_resume(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()
    candidate = {}

    # ---------- Name ----------
    lines = text.split("\n")

    for line in lines:
        if line.strip():
            candidate["full_name"] = line.strip()
            break

    # ---------- Email ----------

    email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
    email = re.search(email_pattern, text)

    if email:
        candidate["email"] = email.group()

    # ---------- Phone ----------

    phone_pattern = r'(\+91[\s-]?)?[6-9]\d{9}'
    phone = re.search(phone_pattern, text)

    if phone:
        candidate["phone"] = phone.group()

    # ---------- Location ----------

    locations = [
        "Bangalore",
        "Bengaluru",
        "Mumbai",
        "Delhi",
        "Hyderabad",
        "Chennai"
    ]

    for city in locations:
        if city.lower() in text.lower():
            candidate["location"] = city
            break

    # ---------- Skills ----------

    skill_list = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "Docker",
        "FastAPI",
        "React",
        "Git"
    ]

    found_skills = []
    for skill in skill_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    candidate["skills"] = found_skills

    return candidate
from normalizer.skills_normalizer import normalize_skills

def test_skills():
    skills = ["python", " SQL ", "FASTAPI", "python"]
    result = normalize_skills(skills)

    assert result == ["FastAPI", "Python", "SQL"]

if __name__ == "__main__":
    test_skills()
    print("Skills test passed.")
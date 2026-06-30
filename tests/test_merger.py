from merger.candidate_merger import merge_candidates

def test_merge():
    csv_candidate = {
        "full_name": "John Smith",
        "email": "john@gmail.com",
        "phone": "+919876543210",
        "location": "Bengaluru",
        "skills": ["Python"]
    }

    resume_candidate = {
        "full_name": "John A. Smith",
        "email": "john@gmail.com",
        "phone": "+919876543210",
        "location": "Bengaluru",
        "skills": ["FastAPI"]
    }

    config = {
        "include_provenance": True,
        "include_confidence": True
    }

    merged = merge_candidates(
        csv_candidate,
        resume_candidate,
        config
    )

    assert merged.full_name == "John A. Smith"
    assert "Python" in merged.skills
    assert "FastAPI" in merged.skills


if __name__ == "__main__":
    test_merge()
    print("Merge test passed.")
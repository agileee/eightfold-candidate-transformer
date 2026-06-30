import json
from utils.field_selector import select_fields

def save_candidate(candidate, config):
    candidate_dict = candidate.model_dump()
    candidate_dict = select_fields(
        candidate_dict,
        config
    )
    with open(
        "output/candidate.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            candidate_dict,
            file,
            indent=4
        )
        
    print("Candidate saved successfully.")
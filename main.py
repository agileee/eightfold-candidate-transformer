import json

from parser.csv_parser import parse_csv
from parser.resume_parser import parse_resume
from normalizer.candidate_normalizer import normalize_candidate
from merger.candidate_merger import merge_candidates
from validator.schema_validator import validate_candidate
from utils.save_output import save_candidate


def load_config():
    with open("config/config.json") as f:
        return json.load(f)

def main():
    config = load_config()
    csv_candidate = parse_csv("input/recruiter.csv")
    resume_candidate = parse_resume("input/resume.txt")
    csv_candidate = normalize_candidate(csv_candidate, config)
    resume_candidate = normalize_candidate(resume_candidate, config)
    candidate = merge_candidates(csv_candidate, resume_candidate, config)
    
    print("\nMerged Candidate")
    errors = validate_candidate(candidate,config)
    if errors:
        print("\nValidation Errors")
        for error in errors:
            print(error)
    else:
        save_candidate(candidate, config)

    print(json.dumps(candidate.model_dump(), indent=4))

if __name__ == "__main__":
    main()
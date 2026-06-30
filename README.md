# Multi-Source Candidate Data Transformer

## Overview

This project was developed as part of the **Eightfold Engineering Intern (Jul–Dec 2026) Assignment**.

The application combines candidate information from multiple sources into a single canonical candidate profile. It accepts data from a structured recruiter CSV and an unstructured resume text file, normalizes the extracted information, merges duplicate fields, validates the final output, and generates a configurable JSON response.

---

## Features

- Parse candidate information from:
  - Structured Recruiter CSV
  - Unstructured Resume TXT
- Normalize candidate data
  - Emails
  - Phone numbers
  - Locations
  - Skills
- Merge duplicate information from multiple sources
- Track provenance of merged fields
- Calculate confidence score
- Runtime configurable output
- Schema validation using Pydantic
- Generate canonical JSON output

---

## Project Structure

```
candidate-transformer/
│
├── config/
│   └── config.json
│
├── input/
│   ├── recruiter.csv
│   └── resume.txt
│
├── merger/
│   ├── candidate_merger.py
│   └── confidence.py
│
├── models/
│   └── candidate.py
│
├── normalizer/
│   ├── candidate_normalizer.py
│   ├── email_normalizer.py
│   ├── location_normalizer.py
│   ├── phone_normalizer.py
│   └── skills_normalizer.py
│
├── output/
│
├── parser/
│   ├── csv_parser.py
│   └── resume_parser.py
│
├── tests/
│
├── utils/
│
├── validator/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python
- Pandas
- Pydantic
- Regular Expressions (Regex)
- JSON

---

## Workflow

```
Recruiter CSV
        │
        ▼
   CSV Parser
        │
        ▼

Resume TXT
        │
        ▼
 Resume Parser
        │
        ▼

Candidate Normalizer
        │
        ▼

 Candidate Merger
        │
        ▼

Schema Validation
        │
        ▼

 JSON Output
```

---

## Configuration

The application behavior is controlled using `config/config.json`.

Supported options include:

- Selecting output fields
- Enabling/disabling provenance
- Enabling/disabling confidence score
- Missing value handling (`null` or omit)

No source code changes are required when updating these settings.

---

## How to Run

### 1. Clone the repository

```bash
git clone <repository-url>
cd candidate-transformer
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run

```bash
python main.py
```

The generated JSON will be saved inside the `output/` directory.

---

## Testing

Basic functionality tests are available inside the `tests/` folder.

Run individual tests using:

```bash
python -m tests.test_email
python -m tests.test_phone
python -m tests.test_location
python -m tests.test_skills
python -m tests.test_merger
```

---

## Design Decisions

- CSV is treated as the structured source.
- Resume TXT is treated as the unstructured source.
- Candidate information is normalized before merging.
- Longer candidate names are preferred during merge when both sources provide a name.
- Skills from both sources are merged and duplicates are removed.
- Provenance records the source of merged fields.
- Confidence score estimates completeness of merged data.

---

## Assumptions

- Recruiter CSV follows the expected column format.
- Resume text contains extractable information.
- Skills are represented as text.
- Education and experience parsing were not implemented because the provided sample inputs did not contain those sections.

---

## Future Improvements

- Support additional resume formats (PDF/DOCX)
- Parse education details
- Parse work experience
- Support LinkedIn/GitHub profile inputs
- Batch processing of multiple candidates
- CLI interface

---

## Author

**Akhil Girish**

Eightfold Engineering Internship Assignment
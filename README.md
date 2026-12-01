# Resuming Analyzer — Group 5

NLP semester project, Emerson University Multan.
Instructor: Syed Ahsan Shah. Submission: Tuesday, 8 December 2026.

Group 5: Iqra Zahoor (06), Fatima Imtiaz (55), Gull Fatima (10),
Amna Khan (12), Bisma Faizan (51).

## What it does
Reads a resume, cleans the text, finds the name, email, phone
and skills, then compares those skills with a job description
and gives a match score.

Sample result: 6 of 7 job skills matched, missing Tableau.
Skill match: 86%.

## How to run
```bash
cd code
python3 step1_extract.py
python3 step2_skills.py
python3 step3_match.py
streamlit run app.py
```

## Files in code/
- `sample_resume.txt` — sample resume
- `sample_job.txt` — sample job description
- `step1_extract.py` — Phase 2: read and clean the text, tokenization
- `step2_skills.py` — Phase 3: find skills by keyword matching
- `step2_extract_details.py` — Phase 3: name, email, phone, skills
- `step3_match.py` — Phase 4: skill match + TF-IDF text match
- `app.py` — Phase 5: Streamlit interface
- `requirements.txt` — for deployment on Streamlit Community Cloud

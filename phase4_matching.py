"""
Phase 4 - Resume and Job Description Matching and Scoring
Builds on the skills list and simple text-processing approach from Phases 1-3.

Main score:
    matched required skills / total required job skills * 100

Additional NLP score:
    TF-IDF + cosine similarity between the full resume and job description.
These are displayed separately because they measure different things.
"""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Same skills list used in Phase 3 (step2_extract_details.py)
SKILLS = [
    "python", "sql", "excel", "power bi", "pandas",
    "machine learning", "deep learning", "nlp",
    "data analysis", "statistics", "tableau",
    "java", "html", "css", "javascript",
    "communication", "teamwork",
]


def clean_text(text):
    """Lowercase text and replace repeated whitespace with one space."""
    return re.sub(r"\s+", " ", text.lower()).strip()


def skills_in(text):
    """
    Find known skills in text.
    Word boundaries prevent a short skill such as 'java' from matching
    inside an unrelated longer word.
    """
    cleaned = clean_text(text)
    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, cleaned):
            found.append(skill)

    return found


def calculate_tfidf_similarity(resume_text, job_text):
    """
    Convert both documents into TF-IDF vectors and compare them
    using cosine similarity. Returns a percentage from 0 to 100.
    """
    documents = [clean_text(resume_text), clean_text(job_text)]

    if not documents[0] or not documents[1]:
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1], tfidf_matrix[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)


def match_resume_to_job(resume_text, job_description):
    """Return all Phase 4 results in one dictionary."""
    resume_skills = skills_in(resume_text)
    job_skills = skills_in(job_description)

    # Skills required by the job that are also in the resume
    matched_skills = [
        skill for skill in job_skills if skill in resume_skills
    ]

    # Skills required by the job but absent from the resume
    missing_skills = [
        skill for skill in job_skills if skill not in resume_skills
    ]

    if job_skills:
        skill_match_percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100
    else:
        skill_match_percentage = 0.0

    tfidf_percentage = calculate_tfidf_similarity(
        resume_text, job_description
    )

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_percentage": round(skill_match_percentage),
        "tfidf_similarity_percentage": tfidf_percentage,
    }


def print_report(result):
    """Display the Phase 4 result in a readable format."""
    print("\n========== RESUME MATCHING REPORT ==========")
    print("Skills found in resume:", result["resume_skills"])
    print("Skills required by job:", result["job_skills"])
    print("\nPresent / matched skills:", result["matched_skills"])
    print("Missing skills:", result["missing_skills"])
    print("\nMain skills match:",
          str(result["skill_match_percentage"]) + "%")
    print("TF-IDF text similarity:",
          str(result["tfidf_similarity_percentage"]) + "%")
    print("============================================")


if __name__ == "__main__":
    # These sample files are included in the same project folder.
    with open("sample_resume.txt", "r", encoding="utf-8") as file:
        resume = file.read()

    with open("sample_job.txt", "r", encoding="utf-8") as file:
        job = file.read()

    result = match_resume_to_job(resume, job)
    print_report(result)

"""
Step 4 - Show it on a web page with Streamlit.
Simple idea: Streamlit turns our Python code into a page.
We paste a resume on the left, a job on the right,
press a button, and it shows the skills and the score.
Run it with: streamlit run app.py
"""

import re
import streamlit as st

SKILLS = [
    "python", "sql", "excel", "power bi", "pandas",
    "machine learning", "deep learning", "nlp",
    "data analysis", "statistics", "tableau",
    "java", "html", "css", "javascript",
    "communication", "teamwork",
]


def skills_in(text):
    """Which skills from our list appear in this text?"""
    clean_text = text.lower()
    return [skill for skill in SKILLS if skill.lower() in clean_text]


def find_email(text):
    match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return match.group(0) if match else "not found"


def find_phone(text):
    match = re.search(r"03\d{2}[- ]?\d{7}", text)
    return match.group(0) if match else "not found"


st.title("Resuming Analyzer - Group 5")
st.write("Paste a resume and a job description, then press Analyze.")

resume_text = st.text_area("Resume text", height=200)
job_text = st.text_area("Job description", height=150)

if st.button("Analyze"):
    if not resume_text.strip() or not job_text.strip():
        st.warning("Please paste both a resume and a job description first.")
    else:
        name = resume_text.strip().split("\n")[0].strip()
        resume_skills = skills_in(resume_text)
        job_skills = skills_in(job_text)
        matched = [skill for skill in job_skills if skill in resume_skills]
        missing = [skill for skill in job_skills if skill not in resume_skills]
        score = len(matched) / len(job_skills) * 100 if job_skills else 0

        st.subheader("Candidate")
        st.write(f"**Name:** {name}")
        st.write(f"**Email:** {find_email(resume_text)}")
        st.write(f"**Phone:** {find_phone(resume_text)}")

        st.subheader("Skills found")
        st.write(resume_skills)

        st.subheader("Match with this job")
        st.write(f"**Job asks for:** {job_skills}")
        st.write(f"**Matched:** {matched}")
        st.write(f"**Missing:** {missing}")
        st.progress(int(score))
        st.write(f"**Match score: {score:.0f}%**")

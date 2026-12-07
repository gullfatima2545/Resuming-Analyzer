"""
Phase 5 - Streamlit web interface for the Resume Analyzer.

This is the Phase 5 interface. It does NOT change the matching logic.
All scoring still comes from Phase 4 (phase4_matching.py):
    match_resume_to_job(resume_text, job_description)

What this file adds:
    1. Upload a resume (.txt, .pdf or .docx) or paste the resume text.
    2. Paste a job description.
    3. Press one button ("Check Match").
    4. See the result in a clean way: score, skills found, skills missing,
       and a simple suggestion about the missing skills.
"""

import html

import streamlit as st
import docx
from pypdf import PdfReader

from phase4_matching import match_resume_to_job


# Nice display names for the skills list (the matcher uses lowercase).
DISPLAY_NAMES = {
    "python": "Python",
    "sql": "SQL",
    "excel": "Excel",
    "power bi": "Power BI",
    "pandas": "Pandas",
    "machine learning": "Machine Learning",
    "deep learning": "Deep Learning",
    "nlp": "NLP",
    "data analysis": "Data Analysis",
    "statistics": "Statistics",
    "tableau": "Tableau",
    "java": "Java",
    "html": "HTML",
    "css": "CSS",
    "javascript": "JavaScript",
    "communication": "Communication",
    "teamwork": "Teamwork",
}


def display_name(skill):
    """Show a skill with its normal capital letters, e.g. 'power bi' -> 'Power BI'."""
    return DISPLAY_NAMES.get(skill, skill.title())


def read_resume_file(uploaded_file):
    """
    Read the text out of an uploaded resume file.
    Supports .txt, .pdf and .docx. Returns "" if the file cannot be read.
    """
    filename = uploaded_file.name.lower()

    try:
        if filename.endswith(".txt"):
            return uploaded_file.read().decode("utf-8", errors="ignore")

        if filename.endswith(".pdf"):
            reader = PdfReader(uploaded_file)
            pages = [page.extract_text() or "" for page in reader.pages]
            return "\n".join(pages)

        if filename.endswith(".docx"):
            document = docx.Document(uploaded_file)
            return "\n".join(paragraph.text for paragraph in document.paragraphs)
    except Exception:
        return ""

    return ""


def load_sample_files():
    """Load the sample resume and sample job into the text boxes."""
    try:
        with open("sample_resume.txt", "r", encoding="utf-8") as file:
            st.session_state["resume_text"] = file.read()
        with open("sample_job.txt", "r", encoding="utf-8") as file:
            st.session_state["job_text"] = file.read()
    except FileNotFoundError:
        st.warning("Sample files (sample_resume.txt, sample_job.txt) were not found.")


def verdict_for(score):
    """One short line that explains what the score means."""
    if score >= 80:
        return "Strong match - this resume covers most of the required skills."
    if score >= 50:
        return "Good match - a few required skills are missing."
    return "Weak match - many required skills are missing."


def skill_pills(skills, kind):
    """Show skills as coloured pills: green for found, peach for missing."""
    if not skills:
        return f'<span class="pill pill-{kind}">None</span>'
    return "".join(
        f'<span class="pill pill-{kind}">{html.escape(display_name(skill))}</span>'
        for skill in skills
    )


# ---------------- Page setup ----------------

st.set_page_config(page_title="Resuming Analyzer - Group 5", layout="centered")

st.markdown(
    """
    <style>
      .stApp { background: linear-gradient(180deg, #F3EFFF 0%, #FFFFFF 340px); }
      .block-container { max-width: 900px; padding-top: 2rem; }
      .header-card {
        background: linear-gradient(135deg, #4B2E83 0%, #7C5CBF 100%);
        color: white; border-radius: 18px; padding: 28px 30px;
        box-shadow: 0 10px 28px rgba(75, 46, 131, 0.28); margin-bottom: 22px;
      }
      .header-card h1 { color: white; margin: 0 0 6px 0; font-size: 2.3rem; }
      .header-card p { color: #E9E2FF; margin: 0; font-size: 1.02rem; }
      .header-badge {
        display: inline-block; background: rgba(255,255,255,0.18);
        border: 1px solid rgba(255,255,255,0.35); border-radius: 999px;
        padding: 3px 12px; font-size: 0.82rem; margin-bottom: 12px;
      }
      .score-card {
        background: white; border: 1px solid #E4DCF7; border-left: 6px solid #7C5CBF;
        border-radius: 16px; padding: 20px 24px; margin: 8px 0 14px 0;
        box-shadow: 0 6px 20px rgba(75, 46, 131, 0.10);
      }
      .score-number { font-size: 3rem; font-weight: 800; color: #4B2E83; line-height: 1; }
      .score-label { color: #6B5B95; font-weight: 600; letter-spacing: .04em; text-transform: uppercase; font-size: .8rem; }
      .pill {
        display: inline-block; border-radius: 999px; padding: 5px 13px;
        margin: 0 6px 8px 0; font-size: 0.92rem; font-weight: 600;
      }
      .pill-found { background: #E6F4EA; color: #137333; border: 1px solid #A8DAB5; }
      .pill-missing { background: #FFF1E6; color: #B3261E; border: 1px solid #F5C6A5; }
      div[data-testid="stProgress"] > div > div > div > div { background-color: #7C5CBF; }
      .stButton > button { border-radius: 999px; font-weight: 700; padding: 0.55rem 1.4rem; }
    </style>
    <div class="header-card">
      <span class="header-badge">Group 5 &middot; NLP Semester Project</span>
      <h1>Resuming Analyzer</h1>
      <p>Upload a resume, paste a job description, and check how well they match.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------- Inputs ----------------

st.subheader("1. Resume")

uploaded_resume = st.file_uploader(
    "Upload your resume", type=["txt", "pdf", "docx"]
)

with st.expander("Or paste your resume text here"):
    st.text_area("Resume text", key="resume_text", height=180)

st.subheader("2. Job description")

st.text_area("Paste the job description here", key="job_text", height=180)

if st.button("Use sample resume and job", on_click=load_sample_files):
    pass

# One button does the whole check.
check_button = st.button("Check Match", type="primary")

# ---------------- Results ----------------

if check_button:
    # The uploaded file is used first. If no file was uploaded,
    # the pasted resume text is used instead.
    if uploaded_resume is not None:
        resume_text = read_resume_file(uploaded_resume)
        if not resume_text.strip():
            st.error(
                "Could not read any text from that file. "
                "Try a text-based PDF or DOCX, or paste the resume text below."
            )
            st.stop()
    else:
        resume_text = st.session_state.get("resume_text", "")

    job_text = st.session_state.get("job_text", "")

    if not resume_text.strip():
        st.warning("Please upload a resume or paste the resume text first.")
        st.stop()

    if not job_text.strip():
        st.warning("Please paste a job description first.")
        st.stop()

    result = match_resume_to_job(resume_text, job_text)

    st.divider()
    st.subheader("Result")

    if not result["job_skills"]:
        st.info(
            "No known skills were found in this job description, "
            "so a match score cannot be calculated. "
            "Try a job description that lists skills such as Python, SQL or Excel."
        )
        st.stop()

    score = result["skill_match_percentage"]

    st.markdown(
        f"""
        <div class="score-card">
          <div class="score-label">Skills match</div>
          <div class="score-number">{score}%</div>
          <div>{html.escape(verdict_for(score))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(score / 100)

    found, missing = st.columns(2)

    with found:
        st.markdown("**Skills found**")
        st.markdown(skill_pills(result["matched_skills"], "found"), unsafe_allow_html=True)

    with missing:
        st.markdown("**Skills missing**")
        if result["missing_skills"]:
            st.markdown(skill_pills(result["missing_skills"], "missing"), unsafe_allow_html=True)
        else:
            st.markdown(
                '<span class="pill pill-found">None - all required skills are present!</span>',
                unsafe_allow_html=True,
            )

    # Simple suggestion, in the words of the Phase 5 plan:
    # "Add these skills if you have them: SQL, Power BI."
    if result["missing_skills"]:
        missing_names = ", ".join(
            display_name(skill) for skill in result["missing_skills"]
        )
        st.info(f"Add these skills if you have them: {missing_names}.")

    st.write(
        f"Text similarity (TF-IDF): {result['tfidf_similarity_percentage']}%"
    )
    st.caption(
        "This is a separate measure. It compares the full resume and job "
        "description texts, not just the skills."
    )

    with st.expander("See all skills"):
        all_resume = ", ".join(
            display_name(skill) for skill in result["resume_skills"]
        )
        all_job = ", ".join(
            display_name(skill) for skill in result["job_skills"]
        )
        st.write("**All skills found in the resume:**", all_resume or "None")
        st.write("**All skills required by the job:**", all_job or "None")


st.divider()
st.caption("Group 5 — Iqra Zahoor · Fatima Imtiaz · Gull Fatima · Amna Khan · Bisma Faizan")

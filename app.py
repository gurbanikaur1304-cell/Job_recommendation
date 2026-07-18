import os

print("=" * 60)
print("RUNNING APP:", os.path.abspath(__file__))
print("=" * 60)

import streamlit as st

from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs
from src.helper import extract_text_from_pdf, ask_ai

st.set_page_config(page_title="Job Recommender", layout="wide")
st.title("📄AI Job Recommender")
st.markdown(
    "Upload your resume and get personalized job recommendations based on your skills and experience from LinkedIn and Naukri"
)

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_file:
    with st.spinner("Extracting text from resume..."):
       resume_text = extract_text_from_pdf(uploaded_file)

    with st.spinner("Summarizing your resume..."):
        summary = ask_ai(
            f"Summarize this resume highlighting the skills,education and experience:\n\n{resume_text}", max_tokens=500)

    with st.spinner("Finding skill Gaps..."):
        gaps = ask_ai(
            f"Analyse this resume and highlight missing skills, certifications and experience that are commonly required for jobs in the field of:\n\n{resume_text}",
            max_tokens=400)

    with st.spinner("Creating Future Roadmap..."):
        roadmap = ask_ai(
            f"Based on this resume suggest a future roadmap to improve this persons's career prospects(Skill to learn,Certification needed,Industry exposure):\n\n{resume_text}",
            max_tokens=400)

    st.markdown("---")

    st.header("📄 Resume Summary")
    st.markdown(f"""
    <div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>
    {summary}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.header("🛠 Skill Gaps & Missing Areas")
    st.markdown(f"""
    <div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>
    {gaps}
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.header("🚀 Future Roadmap & Preparation Strategy")
    st.markdown(f"""
    <div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>
    {roadmap}
    </div>
    """, unsafe_allow_html=True)

    st.success("✅ Analysis Completed Successfully!")

    if st.button("🔍Get Job Recommendations..."):
        with st.spinner("Fetching job recommendations..."):
            keywords = ask_ai(
                f"Based on this resume summary , suggest the best job titles and keywords for searching jobs. Give a comma-separated list only,no explanation.\n\nSummary : {summary}",
                max_tokens=100
            )

            search_keywords_clean = keywords.split(",")[0].strip()

        st.success(f"✅Extracted Job Keywords: {search_keywords_clean}")

        with st.spinner("Fetching jobs from linkedin and naukri..."):
            linkedin_jobs = fetch_linkedin_jobs(search_keywords_clean, rows=60)
            naukri_jobs = fetch_naukri_jobs(search_keywords_clean, rows=60)

        st.markdown("---")
        st.header("💼 Top LinkedIn Jobs")

        if linkedin_jobs:
            for job in linkedin_jobs:
                st.markdown(f"*{job.get('title')}* at {job.get('company')}")
                st.markdown(f"- 📍 {job.get('location')}")
                st.markdown(f"- 🔗 [View Job]({job.get('link')})")
                st.markdown("---")
        else:
            st.warning("No LinkedIn jobs found.")

        st.markdown("---")
        st.header("💼 Top Naukri Jobs (India)")

        if naukri_jobs:
            for job in naukri_jobs:
                st.markdown(f"*{job.get('title')}* at {job.get('company')}")
                st.markdown(f"- 📍 {job.get('location')}")
                st.markdown(f"- 🔗 [View Job]({job.get('link')})")
                st.markdown("---")
        else:
            st.warning("No Naukri jobs found.")
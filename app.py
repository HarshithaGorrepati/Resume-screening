import pandas as pd
import streamlit as st
from matcher import (extract_text, find_experience, find_qualifications,
                     find_skills, recommend)

st.title("Which jobs fit this resume?")
resume = st.file_uploader("Resume (PDF)", type="pdf")
custom = st.text_area("Job description (optional)")

if resume:
    text = extract_text(resume)
    if not text.strip():
        st.error("No text found. This looks like a scanned PDF; upload a text-based one.")
        st.stop()
    st.write("**Skills:**", ", ".join(sorted(find_skills(text))) or "none found")
    st.write("**Qualifications:**", ", ".join(find_qualifications(text)) or "none found")
    st.write("**Experience (years):**", find_experience(text))
    jobs = pd.read_csv("jobs.csv")
    if custom.strip():
        skills = ";".join(sorted(find_skills(custom)))
        if skills:
            jobs = pd.DataFrame([{"title": "Your job description", "description": custom,
                                  "skills": skills, "min_experience": find_experience(custom)}])
        else:
            st.warning("No known skills in that description, showing the default jobs.")
    st.dataframe(recommend(text, jobs), hide_index=True)

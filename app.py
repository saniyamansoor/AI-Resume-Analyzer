import streamlit as st
import pdfplumber

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type="pdf")

skills = ["Python", "Java", "C++", "Machine Learning", "SQL", "HTML", "CSS", "JavaScript"]

if uploaded_file is not None:
    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()

    st.subheader("Resume Text")
    st.write(text)

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    st.subheader("Skills Found")
    st.write(found_skills)

    score = len(found_skills) * 10

    st.subheader("Resume Score")
    st.write(f"{score}/100")

    missing_skills = [skill for skill in skills if skill not in found_skills]

    st.subheader("Suggested Skills to Add")
    st.write(missing_skills)
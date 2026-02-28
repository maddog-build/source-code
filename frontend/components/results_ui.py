import streamlit as st
from backend.logic.scoring import calculate_score
from backend.logic.recommendation import recommend_career
from backend.reports.pdf_generator import generate_pdf

def show_results():
    responses = st.session_state.responses

    score = calculate_score(responses)
    career, courses = recommend_career(score)

    st.success("Test Completed 🎉")
    st.metric("Aptitude Score", score)

    st.subheader("Recommended Career Field")
    st.write(career)

    st.subheader("Suggested Courses")
    for c in courses:
        st.write("•", c)

    pdf_file = generate_pdf(score, career, courses)

    with open(pdf_file, "rb") as f:
        st.download_button(
            "📄 Download Career Report",
            f,
            file_name="career_report.pdf"
        )
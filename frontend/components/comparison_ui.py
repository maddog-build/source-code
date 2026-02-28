import streamlit as st
from backend.data.courses import COURSE_DETAILS

def show_comparison():
    st.subheader("🔍 Course Comparison")

    course_names = list(COURSE_DETAILS.keys())

    col1, col2 = st.columns(2)

    with col1:
        course1 = st.selectbox("Select Course 1", course_names, key="c1")

    with col2:
        course2 = st.selectbox("Select Course 2", course_names, key="c2")

    if course1 and course2:
        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"### {course1}")
            for k, v in COURSE_DETAILS[course1].items():
                st.write(f"**{k}:** {v}")

        with col2:
            st.markdown(f"### {course2}")
            for k, v in COURSE_DETAILS[course2].items():
                st.write(f"**{k}:** {v}")
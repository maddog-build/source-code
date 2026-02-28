print("test_ui loaded successfully")
import streamlit as st
from backend.data.questions import QUESTIONS

OPTIONS = [
    "Strongly Disagree",
    "Disagree",
    "Neutral",
    "Agree",
    "Strongly Agree"
]

def show_test():
    st.info("Answer all 40 questions honestly")

    responses = {}

    for i, q in enumerate(QUESTIONS):
        responses[q] = st.radio(
            q,
            OPTIONS,
            key=f"q_{i}"
        )

    if st.button("Submit Test"):
        st.session_state.responses = responses
        st.session_state.submitted = True
        st.experimental_rerun()
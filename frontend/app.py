import streamlit as st
from components.test_ui import show_test
from components.results_ui import show_results
from components.comparison_ui import show_comparison

st.set_page_config(page_title="PathFinder AI", layout="wide")

st.title("🎓 PathFinder AI")

menu = st.sidebar.radio(
    "Navigation",
    ["Aptitude Test", "Results", "Course Comparison"]
)

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if menu == "Aptitude Test":
    show_test()

elif menu == "Results":
    if st.session_state.submitted:
        show_results()
    else:
        st.warning("Please complete the aptitude test first")

elif menu == "Course Comparison":
    show_comparison()
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS safely
css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    with open(css_path, encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# Sidebar
st.sidebar.title("🎓 EduManage")
st.sidebar.markdown("---")
st.sidebar.markdown("### MAIN MENU")

st.sidebar.page_link("app.py", label="Dashboard", icon="🏠")
st.sidebar.page_link("pages/1_Dashboard.py", label="Overview", icon="📊")
st.sidebar.page_link("pages/2_Register_Student.py", label="Register Student", icon="➕")
st.sidebar.page_link("pages/3_Student_Records.py", label="Student Records", icon="📋")
st.sidebar.page_link("pages/4_Manage_Students.py", label="Manage Students", icon="⚙️")

st.sidebar.markdown("---")
st.sidebar.caption("Student Management System")
st.sidebar.caption("Version 1.0.0")

# Main page
st.title("🎓 Student Management System")

st.write(
    "Welcome to EduManage. Manage student registrations, "
    "academic information and student records."
)

st.info("Select a page from the sidebar to get started.")
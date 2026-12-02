import streamlit as st
import pandas as pd
from database import get_students

st.title("🎓 Student Management Dashboard")

st.markdown(
    "Welcome back, **Administrator!** "
    "Here's your institution's overview."
)

st.divider()

# FETCH ACTUAL STUDENT DATA
students = get_students()

if students:

    df = pd.DataFrame(students)

    # CALCULATE STATISTICS
    total_students = len(df)

    total_courses = df["course"].nunique()

    male_students = len(df[df["gender"] == "Male"])

    female_students = len(df[df["gender"] == "Female"])

    # DASHBOARD METRICS
    st.subheader("📊 Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Students",
        total_students
    )

    col2.metric(
        "Total Courses",
        total_courses
    )

    col3.metric(
        "Male Students",
        male_students
    )

    col4.metric(
        "Female Students",
        female_students
    )

    st.divider()

    # RECENT REGISTRATIONS
    st.subheader("📋 Recent Student Registrations")

    recent_students = df.head(5)

    display_columns = [
        "id",
        "first_name",
        "last_name",
        "email",
        "course",
        "semester"
    ]

    st.dataframe(
        recent_students[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # COURSE DISTRIBUTION
    st.subheader("📚 Course Distribution")

    course_data = df["course"].value_counts()

    st.bar_chart(course_data)

else:

    st.info(
        "No students registered yet. "
        "Register your first student to see dashboard statistics."
    )

st.divider()

st.caption("EduManage | Student Management System")
import streamlit as st
import pandas as pd
from database import get_students

st.title("📋 Student Records")
st.write("View, search and filter all registered students.")

st.divider()

# Fetch actual records from SQLite
students = get_students()

if students:

    df = pd.DataFrame(students)

    # Search
    search = st.text_input("🔍 Search by name, ID, email or course")

    if search:
        mask = df.astype(str).apply(
            lambda col: col.str.contains(
                search, case=False, na=False
            )
        ).any(axis=1)

        df = df[mask]

    st.divider()

    # Filters
    col1, col2, col3 = st.columns(3)

    with col1:
        courses = ["All"] + sorted(
            df["course"].dropna().unique().tolist()
        )
        selected_course = st.selectbox("Course", courses)

    with col2:
        semesters = ["All"] + sorted(
            df["semester"].dropna().unique().tolist()
        )
        selected_semester = st.selectbox("Semester", semesters)

    with col3:
        genders = ["All"] + sorted(
            df["gender"].dropna().unique().tolist()
        )
        selected_gender = st.selectbox("Gender", genders)

    # Apply filters
    if selected_course != "All":
        df = df[df["course"] == selected_course]

    if selected_semester != "All":
        df = df[df["semester"] == selected_semester]

    if selected_gender != "All":
        df = df[df["gender"] == selected_gender]

    st.divider()

    st.subheader(f"Total Records: {len(df)}")

    # Display selected columns
    display_columns = [
        "id", "first_name", "last_name",
        "email", "phone", "course",
        "semester", "gender", "city"
    ]

    st.dataframe(
        df[display_columns],
        use_container_width=True,
        hide_index=True
    )

    # Export CSV
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Student Records",
        csv,
        "students.csv",
        "text/csv"
    )

else:
    st.info("No students registered yet. Register your first student!")
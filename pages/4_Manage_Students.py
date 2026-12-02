import streamlit as st

st.title("⚙️ Manage Students")

students = {
    101: "Rahul Sharma",
    102: "Aman Verma",
    103: "Priya Singh",
    104: "Karan Gill"
}

st.subheader("Select Student")

student_id = st.selectbox(
    "Choose Student ID",
    list(students.keys()),
    format_func=lambda x: f"{x} - {students[x]}"
)

st.divider()

st.subheader("Update Student Information")

with st.form("update_student"):

    name = st.text_input(
        "Student Name",
        students[student_id]
    )

    email = st.text_input("Email Address")

    course = st.selectbox(
        "Course",
        ["CSE", "AIML", "ECE", "IT", "MBA"]
    )

    semester = st.selectbox(
        "Semester",
        [1, 2, 3, 4, 5, 6, 7, 8]
    )

    update = st.form_submit_button("Update Student")

    if update:
        st.success("Update interface working successfully!")

st.divider()

st.subheader("Delete Student")

confirm = st.checkbox("I confirm that I want to delete this student.")

if st.button("🗑️ Delete Student", type="primary"):

    if confirm:
        st.success(f"Student {students[student_id]} selected for deletion.")

    else:
        st.warning("Please confirm before deleting.")
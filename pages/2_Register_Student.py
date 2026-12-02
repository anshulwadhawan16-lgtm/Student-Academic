import streamlit as st
from database import add_student

st.set_page_config(
    page_title="Register Student | EduManage",
    page_icon="➕",
    layout="wide"
)

st.title("➕ Register New Student")
st.write("Enter student details to register a new student.")
st.divider()

with st.form("student_registration"):

    # PERSONAL INFORMATION
    st.subheader("👤 Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        first_name = st.text_input("First Name *")
        email = st.text_input("Email Address *")
        dob = st.date_input("Date of Birth")

    with col2:
        last_name = st.text_input("Last Name *")
        phone = st.text_input("Phone Number")
        gender = st.selectbox(
            "Gender",
            ["Select", "Male", "Female", "Other"]
        )

    st.divider()

    # FAMILY INFORMATION
    st.subheader("👨‍👩‍👦 Family Information")

    col1, col2 = st.columns(2)

    with col1:
        father_name = st.text_input("Father's Name")
        father_phone = st.text_input("Father's Contact Number")

    with col2:
        mother_name = st.text_input("Mother's Name")
        mother_occupation = st.text_input("Mother's Occupation")

    st.divider()

    # ACADEMIC INFORMATION
    st.subheader("🎓 Academic Information")

    col1, col2 = st.columns(2)

    with col1:
        course = st.selectbox(
            "Course",
            ["CSE", "CSE AIML", "ECE", "IT", "MBA"]
        )

        department = st.text_input("Department")

    with col2:
        semester = st.selectbox(
            "Semester",
            [1, 2, 3, 4, 5, 6, 7, 8]
        )

        admission_date = st.date_input("Admission Date")

    st.divider()

    # ADDRESS INFORMATION
    st.subheader("📍 Address Information")

    address = st.text_area("Full Address")

    col1, col2 = st.columns(2)

    with col1:
        city = st.text_input("City")

    with col2:
        state = st.text_input("State")

    st.divider()

    submit = st.form_submit_button(
        "Register Student",
        use_container_width=True
    )

    # SAVE TO SQLITE
    if submit:

        if not first_name.strip() or not last_name.strip() or not email.strip():
            st.error("Please fill in First Name, Last Name and Email.")

        elif gender == "Select":
            st.error("Please select a gender.")

        else:

            student_data = (
                first_name.strip(),
                last_name.strip(),
                email.strip().lower(),
                phone.strip(),
                str(dob),
                gender,
                father_name.strip(),
                father_phone.strip(),
                mother_name.strip(),
                mother_occupation.strip(),
                course,
                department.strip(),
                semester,
                str(admission_date),
                address.strip(),
                city.strip(),
                state.strip()
            )

            try:
                add_student(student_data)

                st.success(
                    f"Student {first_name} {last_name} registered successfully!"
                )

                st.balloons()

            except Exception as e:
                if "UNIQUE constraint failed" in str(e):
                    st.error("This email address is already registered.")
                else:
                    st.error(f"Registration failed: {e}")
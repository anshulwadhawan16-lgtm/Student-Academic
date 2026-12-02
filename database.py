import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "students.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            dob TEXT,
            gender TEXT,
            father_name TEXT,
            father_phone TEXT,
            mother_name TEXT,
            mother_occupation TEXT,
            course TEXT,
            department TEXT,
            semester INTEGER,
            admission_date TEXT,
            address TEXT,
            city TEXT,
            state TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_student(data):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (
            first_name, last_name, email, phone, dob,
            gender, father_name, father_phone,
            mother_name, mother_occupation, course,
            department, semester, admission_date,
            address, city, state
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()


def get_students():

    conn = get_connection()

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students ORDER BY id DESC")

    students = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return students


def update_student(student_id, data):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET first_name=?, last_name=?, email=?,
            phone=?, dob=?, gender=?, father_name=?,
            father_phone=?, mother_name=?,
            mother_occupation=?, course=?, department=?,
            semester=?, admission_date=?, address=?,
            city=?, state=?
        WHERE id=?
    """, (*data, student_id))

    conn.commit()
    conn.close()


def delete_student(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )

    conn.commit()
    conn.close()


create_table()
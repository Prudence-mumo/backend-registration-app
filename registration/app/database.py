import sqlite3
from contextlib import contextmanager

sqlite_file_name = "school.db"

@contextmanager
def get_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    except Exception as e:
        connection.rollback()
        raise e
    finally:
        connection.close()

def create_table():
    with get_connection() as connection:
        # 1. Students Table
        connection.execute('''CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            email TEXT NOT NULL,
            country TEXT NOT NULL,
            id_number TEXT NOT NULL
        )''')
        
        # 2. Teachers Table (5+ attributes)
        connection.execute('''CREATE TABLE IF NOT EXISTS teachers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            department TEXT NOT NULL,
            office TEXT NOT NULL,
            hire_date TEXT NOT NULL
        )''')
        
        # 3. Courses Table (5+ attributes)
        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_code TEXT NOT NULL,
            title TEXT NOT NULL,
            credits INTEGER NOT NULL,
            department TEXT NOT NULL,
            description TEXT NOT NULL
        )''')

# --- STUDENT SQL OPERATIONS ---
def add_student(name, age, email, country, id_number):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO students (name, age, email, country, id_number) VALUES (?, ?, ?, ?, ?)',
            (name, age, email, country, id_number)
        )

def get_students():
    with get_connection() as connection:
        cursor = connection.execute('SELECT * FROM students')
        return [dict(row) for row in cursor.fetchall()]



def add_teacher(name, email, department, office, hire_date):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO teachers (name, email, department, office, hire_date) VALUES (?, ?, ?, ?, ?)',
            (name, email, department, office, hire_date)
        )

def get_teachers():
    with get_connection() as connection:
        cursor = connection.execute('SELECT * FROM teachers')
        return [dict(row) for row in cursor.fetchall()]

def get_teacher_by_id(teacher_id):
    with get_connection() as connection:
        cursor = connection.execute('SELECT * FROM teachers WHERE id = ?', (teacher_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def update_teacher(teacher_id, name, email, department, office, hire_date):
    with get_connection() as connection:
        connection.execute(
            'UPDATE teachers SET name = ?, email = ?, department = ?, office = ?, hire_date = ? WHERE id = ?',
            (name, email, department, office, hire_date, teacher_id)
        )

def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM teachers WHERE id = ?', (teacher_id,))



def add_course(course_code, title, credits, department, description):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO courses (course_code, title, credits, department, description) VALUES (?, ?, ?, ?, ?)',
            (course_code, title, credits, department, description)
        )

def get_courses():
    with get_connection() as connection:
        cursor = connection.execute('SELECT * FROM courses')
        return [dict(row) for row in cursor.fetchall()]

def get_course_by_id(course_id):
    with get_connection() as connection:
        cursor = connection.execute('SELECT * FROM courses WHERE id = ?', (course_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def update_course(course_id, course_code, title, credits, department, description):
    with get_connection() as connection:
        connection.execute(
            'UPDATE courses SET course_code = ?, title = ?, credits = ?, department = ?, description = ? WHERE id = ?',
            (course_code, title, credits, department, description, course_id)
        )

def delete_course(course_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM courses WHERE id = ?', (course_id,))

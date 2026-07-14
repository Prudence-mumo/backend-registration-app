from database import get_connection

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

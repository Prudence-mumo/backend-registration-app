from database import get_connection

def add_teacher(name, email, department, office, hire_date):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO teachers (name, email, department, office, hire_date) VALUES (?, ?, ?, ?, ?)',
            (name, email, department, office, hire_date)
        )
        connection.commit()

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
        connection.commit()

def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM teachers WHERE id = ?', (teacher_id,))
        connection.commit()

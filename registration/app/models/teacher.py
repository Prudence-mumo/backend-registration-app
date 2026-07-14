from database import get_connection

def create_table():
    with get_connection() as connection:

        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_code TEXT NOT NULL,
            title TEXT NOT NULL,
            credits INTEGER NOT NULL,
            department TEXT NOT NULL,
            description TEXT NOT NULL
        )''')
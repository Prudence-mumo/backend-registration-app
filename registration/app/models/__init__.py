from models import course, student, teacher

def create_tables():
    course.create_table()
    student.create_table()
    teacher.create_table()



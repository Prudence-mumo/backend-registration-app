from repositories.student import (
    add_student,
    get_students,
    get_student_by_id,
    update_student,
    delete_student,
)

def create_new_student(name, age, email, country, id_number):
    return add_student(name, age, email, country, id_number)

def retrieve_all_students():
    return get_students()

def retrieve_student_by_id(student_id):
    return get_student_by_id(student_id)

def modify_existing_student(student_id, name, age, email, country, id_number):
    return update_student(student_id, name, age, email, country, id_number)

def remove_existing_student(student_id):
    return delete_student(student_id)

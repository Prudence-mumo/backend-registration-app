from repositories.teacher import (
    add_teacher,
    get_teachers,
    get_teacher_by_id,
    update_teacher,
    delete_teacher,
)

def create_new_teacher(name, email, department, office, hire_date):
    return add_teacher(name, email, department, office, hire_date)

def retrieve_all_teachers():
    return get_teachers()

def retrieve_teacher_by_id(teacher_id):
    return get_teacher_by_id(teacher_id)

def modify_existing_teacher(teacher_id, name, email, department, office, hire_date):
    return update_teacher(teacher_id, name, email, department, office, hire_date)

def remove_existing_teacher(teacher_id):
    return delete_teacher(teacher_id)

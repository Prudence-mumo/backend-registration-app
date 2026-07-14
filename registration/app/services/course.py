from repositories.course import (
    add_course,
    get_courses,
    get_course_by_id,
    update_course,
    delete_course,
)

def create_new_course(course_code, title, credits, department, description):
    return add_course(course_code, title, credits, department, description)

def retrieve_all_courses():
    return get_courses()

def retrieve_course_by_id(course_id):
    return get_course_by_id(course_id)

def modify_existing_course(course_id, course_code, title, credits, department, description):
    return update_course(course_id, course_code, title, credits, department, description)

def remove_existing_course(course_id):
    return delete_course(course_id)

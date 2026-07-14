from fastapi import APIRouter, HTTPException
from schemas.course import Course
from services.course import (
    create_new_course,
    retrieve_all_courses,
    retrieve_course_by_id,
    modify_existing_course,
    remove_existing_course,
)

router = APIRouter(prefix="/courses", tags=["courses"])

@router.post("")
def register_course(course: Course):
    create_new_course(
        course_code=course.course_code,
        title=course.title,
        credits=course.credits,
        department=course.department,
        description=course.description
    )
    return {"message": "Course created successfully", "course": course}

@router.get("")
def list_courses():
    return retrieve_all_courses()

@router.get("/{course_id}")
def view_course(course_id: int):
    course = retrieve_course_by_id(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/{course_id}")
def modify_course(course_id: int, course: Course):
    existing = retrieve_course_by_id(course_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Course not found")
    modify_existing_course(
        course_id=course_id,
        course_code=course.course_code,
        title=course.title,
        credits=course.credits,
        department=course.department,
        description=course.description
    )
    return {"message": f"Course with ID {course_id} updated"}

@router.delete("/{course_id}")
def remove_course(course_id: int):
    existing = retrieve_course_by_id(course_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Course not found")
    remove_existing_course(course_id)
    return {"message": f"Course with ID {course_id} deleted"}

from fastapi import APIRouter, HTTPException
from schemas.student import Student
from services.student import (
    create_new_student,
    retrieve_all_students,
    retrieve_student_by_id,
    modify_existing_student,
    remove_existing_student,
)

router = APIRouter(prefix="/students", tags=["students"])

@router.get("")
def list_students():
    return retrieve_all_students()

@router.post("")
def register_student(student: Student):
    create_new_student(
        name=student.name,
        age=student.age,
        email=student.email,
        country=student.country,
        id_number=student.id_number
    )
    return {"message": "student registered", "student": student}

@router.get("/{student_id}")
def view_student(student_id: int):
    student = retrieve_student_by_id(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.put("/{student_id}")
def modify_student(student_id: int, student: Student):
    existing = retrieve_student_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")
    modify_existing_student(
        student_id=student_id,
        name=student.name,
        age=student.age,
        email=student.email,
        country=student.country,
        id_number=student.id_number
    )
    return {"message": "student updated", "student": student}

@router.delete("/{student_id}")
def remove_student(student_id: int):
    existing = retrieve_student_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")
    remove_existing_student(student_id)
    return {"message": "student deleted"}

from fastapi import APIRouter, HTTPException
from schemas.teacher import Teacher
from services.teacher import (
    create_new_teacher,
    retrieve_all_teachers,
    retrieve_teacher_by_id,
    modify_existing_teacher,
    remove_existing_teacher,
)

router = APIRouter(prefix="/teachers", tags=["teachers"])

@router.post("")
def register_teacher(teacher: Teacher):
    create_new_teacher(
        name=teacher.name,
        email=teacher.email,
        department=teacher.department,
        office=teacher.office,
        hire_date=teacher.hire_date
    )
    return {"message": "Teacher registered successfully", "teacher": teacher}

@router.get("")
def list_teachers():
    return retrieve_all_teachers()

@router.get("/{teacher_id}")
def view_teacher(teacher_id: int):
    teacher = retrieve_teacher_by_id(teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher

@router.put("/{teacher_id}")
def modify_teacher(teacher_id: int, teacher: Teacher):
    existing = retrieve_teacher_by_id(teacher_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Teacher not found")
    modify_existing_teacher(
        teacher_id=teacher_id,
        name=teacher.name,
        email=teacher.email,
        department=teacher.department,
        office=teacher.office,
        hire_date=teacher.hire_date
    )
    return {"message": f"Teacher with ID {teacher_id} updated"}

@router.delete("/{teacher_id}")
def remove_teacher(teacher_id: int):
    existing = retrieve_teacher_by_id(teacher_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Teacher not found")
    remove_existing_teacher(teacher_id)
    return {"message": f"Teacher with ID {teacher_id} deleted"}

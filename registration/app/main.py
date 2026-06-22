from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import create_table, add_student, get_students
import database

app = FastAPI()


create_table()


class Student(BaseModel):
    name: str
    age: int
    email: str
    country: str
    id_number: str

class TeacherCreate(BaseModel):
    name: str
    email: str
    department: str
    office: str
    hire_date: str

class CourseCreate(BaseModel):
    course_code: str
    title: str
    credits: int
    department: str
    description: str



@app.get("/")
def home():
    return {"message": "Welcome to my API server"}



@app.get("/students")
def list_students():
    students = get_students()
    return students

@app.post("/students")
def register_student(student: Student):
    add_student(
        name=student.name,
        age=student.age,
        email=student.email,
        country=student.country,
        id_number=student.id_number
    )
    return {"message": "student registered", "student": student}



@app.post("/teachers")
def register_teacher(teacher: TeacherCreate):
    database.add_teacher(
        name=teacher.name,
        email=teacher.email,
        department=teacher.department,
        office=teacher.office,
        hire_date=teacher.hire_date
    )
    return {"message": "Teacher registered successfully", "teacher": teacher}

@app.get("/teachers")
def list_teachers():
    return database.get_teachers()

@app.get("/teachers/{teacher_id}")
def view_teacher(teacher_id: int):
    teacher = database.get_teacher_by_id(teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher

@app.put("/teachers/{teacher_id}")
def modify_teacher(teacher_id: int, teacher: TeacherCreate):
    existing = database.get_teacher_by_id(teacher_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Teacher not found")
    database.update_teacher(
        teacher_id=teacher_id,
        name=teacher.name,
        email=teacher.email,
        department=teacher.department,
        office=teacher.office,
        hire_date=teacher.hire_date
    )
    return {"message": f"Teacher with ID {teacher_id} updated"}

@app.delete("/teachers/{teacher_id}")
def remove_teacher(teacher_id: int):
    existing = database.get_teacher_by_id(teacher_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Teacher not found")
    database.delete_teacher(teacher_id)
    return {"message": f"Teacher with ID {teacher_id} deleted"}



@app.post("/courses")
def register_course(course: CourseCreate):
    database.add_course(
        course_code=course.course_code,
        title=course.title,
        credits=course.credits,
        department=course.department,
        description=course.description
    )
    return {"message": "Course created successfully", "course": course}

@app.get("/courses")
def list_courses():
    return database.get_courses()

@app.get("/courses/{course_id}")
def view_course(course_id: int):
    course = database.get_course_by_id(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@app.put("/courses/{course_id}")
def modify_course(course_id: int, course: CourseCreate):
    existing = database.get_course_by_id(course_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Course not found")
    database.update_course(
        course_id=course_id,
        course_code=course.course_code,
        title=course.title,
        credits=course.credits,
        department=course.department,
        description=course.description
    )
    return {"message": f"Course with ID {course_id} updated"}

@app.delete("/courses/{course_id}")
def remove_course(course_id: int):
    existing = database.get_course_by_id(course_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Course not found")
    database.delete_course(course_id)
    return {"message": f"Course with ID {course_id} deleted"}

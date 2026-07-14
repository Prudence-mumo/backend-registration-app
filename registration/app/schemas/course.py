from pydantic import BaseModel
class Course(BaseModel):
    course_code: str
    title: str
    credits: int
    department: str
    description: str

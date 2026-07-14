from pydantic import BaseModel
class Teacher(BaseModel):
    name: str
    email: str
    department: str
    office: str
    hire_date: str
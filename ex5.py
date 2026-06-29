from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()
students = [
    {
        "full_name": "Existing Student",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "python",
        "phone": "0123456789"
    }
]
class Student(BaseModel):
    full_name: str = Field( min_length=3)
    email: EmailStr
    age: int = Field(ge=15, le=60)
    phone: str = Field(pattern=r"^\d{10,11}$")
    course: str
    note: Optional[str] = Field(default=None, max_length=200)

@app.post("/students/register")
def register_student(student: Student):
    new_student = {
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "phone": student.phone,
        "course": student.course,
        "note": student.note
    }
    students.append(new_student)
    return {
        "message": "Đăng ký học viên thành công",
        "data": new_student
    }
from pydantic import BaseModel
from typing import List


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class CourseResponse(BaseModel):
    id: int
    name: str
    status: str

    class Config:
        from_attributes = True


class DepartmentResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentResponse
    courses: List[CourseResponse]
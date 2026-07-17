from fastapi import HTTPException
from sqlalchemy.orm import Session

from models.student_model import StudentModel


def get_student_detail(
        student_id: int,
        db: Session
):

    student = db.query(
        StudentModel
    ).filter(
        StudentModel.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    courses = []

    for enrollment in student.enrollments:
        courses.append(enrollment.course)

    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": student.department,
        "courses": courses
    }
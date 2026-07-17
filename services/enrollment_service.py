from fastapi import HTTPException
from sqlalchemy.orm import Session

from models.student_model import StudentModel
from models.course_model import CourseModel
from models.enrollment_model import EnrollmentModel


def create_enrollment(
        student_id: int,
        course_id: int,
        db: Session
):

    student = db.query(StudentModel).filter(
        StudentModel.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Student is inactive"
        )

    course = db.query(CourseModel).filter(
        CourseModel.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    if course.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Course is closed"
        )

    existed = db.query(
        EnrollmentModel
    ).filter(
        EnrollmentModel.student_id == student_id,
        EnrollmentModel.course_id == course_id
    ).first()

    if existed:
        raise HTTPException(
            status_code=400,
            detail="Already enrolled"
        )

    enrollment = EnrollmentModel(
        student_id=student_id,
        course_id=course_id
    )

    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)

    return enrollment
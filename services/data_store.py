from sqlalchemy.orm import Session

from models.department_model import DepartmentModel
from models.student_model import StudentModel
from models.course_model import CourseModel
from models.enrollment_model import EnrollmentModel


def seed_data(db: Session):

    if db.query(DepartmentModel).first():
        return

    dep1 = DepartmentModel(
        name="Information Technology"
    )

    dep2 = DepartmentModel(
        name="Business Administration"
    )

    db.add_all([dep1, dep2])
    db.commit()

    student1 = StudentModel(
        full_name="Nguyen Van A",
        status="ACTIVE",
        department_id=dep1.id
    )

    student2 = StudentModel(
        full_name="Tran Thi B",
        status="INACTIVE",
        department_id=dep2.id
    )

    db.add_all([student1, student2])
    db.commit()

    course1 = CourseModel(
        name="Python",
        status="OPEN"
    )

    course2 = CourseModel(
        name="FastAPI",
        status="OPEN"
    )

    course3 = CourseModel(
        name="Java Core",
        status="CLOSED"
    )

    db.add_all([course1, course2, course3])
    db.commit()

    enrollment = EnrollmentModel(
        student_id=student1.id,
        course_id=course1.id
    )

    db.add(enrollment)
    db.commit()
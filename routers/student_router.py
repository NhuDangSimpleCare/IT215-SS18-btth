from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from services.student_service import get_student_detail
from schemas.enrollment_schema import StudentDetailResponse

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get(
    "/{student_id}",
    response_model=StudentDetailResponse
)
def get_student(
        student_id: int,
        db: Session = Depends(get_db)
):
    return get_student_detail(
        student_id,
        db
    )
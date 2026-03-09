from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.user_repository import UserRepository
from app.repositories.course_repository import CourseRepository
from app.services.enrollment_service import EnrollmentService
from app.schemas.enrollment_schema import EnrollmentCreate
from app.utils.response import success_response

router = APIRouter(tags=["Enrollments"])


@router.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(payload: EnrollmentCreate, db: Session = Depends(get_db)):
    service = EnrollmentService(
        EnrollmentRepository(db),
        UserRepository(db),
        CourseRepository(db)
    )
    enrollment = service.create_enrollment(payload.user_id, payload.course_id)
    return success_response("Enrollment created successfully", enrollment)


@router.get("/users/{user_id}/courses")
def get_user_courses(user_id: int, db: Session = Depends(get_db)):
    service = EnrollmentService(
        EnrollmentRepository(db),
        UserRepository(db),
        CourseRepository(db)
    )
    result = service.get_user_courses(user_id)
    return success_response("User courses retrieved successfully", result)
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.repositories.course_repository import CourseRepository
from app.services.course_service import CourseService
from app.schemas.course_schema import CourseCreate, CourseUpdate
from app.utils.response import success_response

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_course(payload: CourseCreate, db: Session = Depends(get_db)):
    service = CourseService(CourseRepository(db))
    course = service.create_course(payload.title, payload.description, payload.workload)
    return success_response("Course created successfully", course)


@router.get("")
def list_courses(db: Session = Depends(get_db)):
    service = CourseService(CourseRepository(db))
    courses = service.list_courses()
    return success_response("Courses retrieved successfully", courses)


@router.get("/{course_id}")
def get_course(course_id: int, db: Session = Depends(get_db)):
    service = CourseService(CourseRepository(db))
    course = service.get_course(course_id)
    return success_response("Course retrieved successfully", course)


@router.put("/{course_id}")
def update_course(course_id: int, payload: CourseUpdate, db: Session = Depends(get_db)):
    service = CourseService(CourseRepository(db))
    course = service.update_course(course_id, payload.title, payload.description, payload.workload)
    return success_response("Course updated successfully", course)


@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    service = CourseService(CourseRepository(db))
    service.delete_course(course_id)
    return success_response("Course deleted successfully", None)
from app.entities.models import Enrollment
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.user_repository import UserRepository
from app.repositories.course_repository import CourseRepository
from app.core.exceptions import AppException


class EnrollmentService:
    def __init__(
        self,
        enrollment_repository: EnrollmentRepository,
        user_repository: UserRepository,
        course_repository: CourseRepository,
    ):
        self.enrollment_repository = enrollment_repository
        self.user_repository = user_repository
        self.course_repository = course_repository

    def create_enrollment(self, user_id: int, course_id: int):
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise AppException("User not found", 404)

        course = self.course_repository.get_by_id(course_id)
        if not course:
            raise AppException("Course not found", 404)

        existing_enrollment = self.enrollment_repository.get_by_user_and_course(user_id, course_id)
        if existing_enrollment:
            raise AppException("Enrollment already exists", 409)

        enrollment = Enrollment(user_id=user_id, course_id=course_id)
        return self.enrollment_repository.create(enrollment)

    def get_user_courses(self, user_id: int):
        user = self.enrollment_repository.get_user_with_courses(user_id)
        if not user:
            raise AppException("User not found", 404)

        courses = [enrollment.course for enrollment in user.enrollments]
        return {
            "user": user,
            "courses": courses
        }
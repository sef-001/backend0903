from app.entities.models import Course
from app.repositories.course_repository import CourseRepository
from app.core.exceptions import AppException


class CourseService:
    def __init__(self, repository: CourseRepository):
        self.repository = repository

    def create_course(self, title: str, description: str, workload: int):
        course = Course(title=title, description=description, workload=workload)
        return self.repository.create(course)

    def list_courses(self):
        return self.repository.get_all()

    def get_course(self, course_id: int):
        course = self.repository.get_by_id(course_id)
        if not course:
            raise AppException("Course not found", 404)
        return course

    def update_course(self, course_id: int, title: str, description: str, workload: int):
        course = self.repository.get_by_id(course_id)
        if not course:
            raise AppException("Course not found", 404)

        course.title = title
        course.description = description
        course.workload = workload
        self.repository.update()
        return course

    def delete_course(self, course_id: int):
        course = self.repository.get_by_id(course_id)
        if not course:
            raise AppException("Course not found", 404)

        self.repository.delete(course)
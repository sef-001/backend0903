from sqlalchemy.orm import Session, joinedload
from app.entities.models import Enrollment, User


class EnrollmentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, enrollment: Enrollment):
        self.db.add(enrollment)
        self.db.commit()
        self.db.refresh(enrollment)
        return enrollment

    def get_by_user_and_course(self, user_id: int, course_id: int):
        return (
            self.db.query(Enrollment)
            .filter(Enrollment.user_id == user_id, Enrollment.course_id == course_id)
            .first()
        )

    def get_user_with_courses(self, user_id: int):
        return (
            self.db.query(User)
            .options(joinedload(User.enrollments).joinedload(Enrollment.course))
            .filter(User.id == user_id)
            .first()
        )
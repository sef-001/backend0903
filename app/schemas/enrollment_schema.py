from pydantic import BaseModel
from datetime import datetime
from app.schemas.course_schema import CourseOut
from app.schemas.user_schema import UserOut


class EnrollmentCreate(BaseModel):
    user_id: int
    course_id: int


class EnrollmentOut(BaseModel):
    id: int
    user_id: int
    course_id: int
    enrolled_at: datetime

    class Config:
        from_attributes = True


class UserCoursesResponse(BaseModel):
    user: UserOut
    courses: list[CourseOut]
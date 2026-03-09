from pydantic import BaseModel, Field


class CourseCreate(BaseModel):
    title: str
    description: str
    workload: int = Field(gt=0)


class CourseUpdate(BaseModel):
    title: str
    description: str
    workload: int = Field(gt=0)


class CourseOut(BaseModel):
    id: int
    title: str
    description: str
    workload: int

    class Config:
        from_attributes = True
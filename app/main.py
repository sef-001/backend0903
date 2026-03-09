from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.database import Base, engine
from app.core.exceptions import AppException
from app.utils.response import error_response
from app.controllers.user_controller import router as user_router
from app.controllers.course_controller import router as course_router
from app.controllers.enrollment_controller import router as enrollment_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="StudyManager API")


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(exc.message, None)
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=error_response("Internal server error", None)
    )


app.include_router(user_router)
app.include_router(course_router)
app.include_router(enrollment_router)
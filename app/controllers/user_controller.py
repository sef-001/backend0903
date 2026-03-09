from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserUpdate
from app.utils.response import success_response

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    user = service.create_user(payload.name, payload.email)
    return success_response("User created successfully", user)


@router.get("")
def list_users(db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    users = service.list_users()
    return success_response("Users retrieved successfully", users)


@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    user = service.get_user(user_id)
    return success_response("User retrieved successfully", user)


@router.put("/{user_id}")
def update_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    user = service.update_user(user_id, payload.name, payload.email)
    return success_response("User updated successfully", user)


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    service.delete_user(user_id)
    return success_response("User deleted successfully", None)
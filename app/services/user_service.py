from app.entities.models import User
from app.repositories.user_repository import UserRepository
from app.core.exceptions import AppException


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(self, name: str, email: str):
        existing_user = self.repository.get_by_email(email)
        if existing_user:
            raise AppException("Email already registered", 409)

        user = User(name=name, email=email)
        return self.repository.create(user)

    def list_users(self):
        return self.repository.get_all()

    def get_user(self, user_id: int):
        user = self.repository.get_by_id(user_id)
        if not user:
            raise AppException("User not found", 404)
        return user

    def update_user(self, user_id: int, name: str, email: str):
        user = self.repository.get_by_id(user_id)
        if not user:
            raise AppException("User not found", 404)

        email_owner = self.repository.get_by_email(email)
        if email_owner and email_owner.id != user_id:
            raise AppException("Email already registered", 409)

        user.name = name
        user.email = email
        self.repository.update()
        return user

    def delete_user(self, user_id: int):
        user = self.repository.get_by_id(user_id)
        if not user:
            raise AppException("User not found", 404)

        self.repository.delete(user)
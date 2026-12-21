import re
from models.user import User
from repositories.user_repository import UserRepository

class UserService:
    def __init__(self):
        self.user_repository=UserRepository()
    def create_user(self,username:str,email:str):
        username=username.strip()
        if not username:
            raise ValueError("Username cannot be empty.")
        email=email.strip().lower()
        email_pattern=r"^[\w.-]+@[\w.-]+\.\w+$"
        if not re.match(email_pattern,email):
            raise ValueError("Invalid email address")
        existing_user=self.user_repository.get_user_by_email(email)
        if existing_user:
            raise ValueError("A user with this email already exists.")
        user=User(
            user_id=None,
            username=username,
            email=email
        )
        return self.user_repository.create_user(user)
    def get_user(self,user_id:int):
        if(user_id<=0):
            raise ValueError("User ID must be positive.")
        return self.user_repository.get_user_by_id(user_id)
    def get_user_by_email(self,email:str):
        email=email.strip().lower()
        if not email:
            raise ValueError("Email cannot be empty.")
        return self.user_repository.get_user_by_email(email)
from app.core import security
from app.models.users import UserLogin
from app.repository.AuthRepository import AuthRepository


class AuthService:
    def __init__(self, repository: AuthRepository) -> None:
        self.repository = repository

    def register(self, payload: UserLogin):
        user = self.repository.find_user(payload)

        if user:
            return None

        hash_pass = security.hash_password(payload.password)
        result = self.
        pass
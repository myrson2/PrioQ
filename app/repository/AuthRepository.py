from select import select

from sqlalchemy.orm import Session

from app.models.users import UserLogin, User


class AuthRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def find_user(self, payload: UserLogin) -> User | None:
        query = select(User).where(User.email == payload.email)
        result = self.db.scalar(query)
        return result

    def create(self, payload: UserLogin) -> User:


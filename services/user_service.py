from repos.base_repo import Repository
from schemas.user import User

class UserService:
    def __init__(self, repository: Repository):
        self.repository = repository

    def register(self, user: User) -> None:
        self.repository.save(user.__dict__)

    def find_by_email(self, email: str) -> User:
        data = self.repository.find_by_email(email)
        if data is None:
            raise ValueError("User with such email is not found")
        return User(**data)
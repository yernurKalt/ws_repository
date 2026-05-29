from dataclasses import dataclass
from typing import Protocol
from db.db import get_db
from repos.base_repo import Repository
from repos.in_memory import InMemoryRepository
from repos.json_repo import JsonRepository
from repos.sqlite_repo import SqliteRepo
from services.user_service import UserService
from schemas.user import User


if __name__ == "__main__":
    #in_memory_repo = InMemoryRepository()
    # user_service = UserService(in_memory_repo)
    json_repo = JsonRepository("users.json")
    sqlite_repo = SqliteRepo(get_db())
    user_service = UserService(sqlite_repo)
    user1 = User("Alice", "alice@example.com", 30)
    user_service.register(user1)
    print(user_service.find_by_email("alice@example.com"))

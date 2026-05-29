import pytest

from repos.in_memory import InMemoryRepository
from schemas.user import User
from services.user_service import UserService


@pytest.fixture
def service():
    return UserService(InMemoryRepository())


def test_register_then_find(service):
    user = User("Alice", "alice@example.com", 30)
    service.register(user)
    found = service.find_by_email("alice@example.com")
    assert found == user
    assert isinstance(found, User)


def test_find_unknown_email_raises(service):
    with pytest.raises(ValueError, match="User with such email is not found"):
        service.find_by_email("ghost@example.com")


def test_register_persists_user_dict_to_repository():
    repo = InMemoryRepository()
    service = UserService(repo)
    service.register(User("Bob", "bob@example.com", 25))
    assert repo.all_data["bob@example.com"] == {
        "name": "Bob",
        "email": "bob@example.com",
        "age": 25,
    }


def test_duplicate_registration_propagates_error(service):
    service.register(User("Alice", "alice@example.com", 30))
    with pytest.raises(ValueError, match="duplicate email"):
        service.register(User("Alice", "alice@example.com", 30))


def test_service_uses_injected_repository():
    class FakeRepo:
        def __init__(self):
            self.saved = None

        def save(self, data):
            self.saved = data

        def find_by_email(self, email):
            return {"name": "X", "email": email, "age": 1}

    repo = FakeRepo()
    service = UserService(repo)
    service.register(User("X", "x@example.com", 1))
    assert repo.saved == {"name": "X", "email": "x@example.com", "age": 1}
    assert service.find_by_email("x@example.com") == User("X", "x@example.com", 1)

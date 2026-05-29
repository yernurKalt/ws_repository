import pytest

from repos.in_memory import InMemoryRepository


@pytest.fixture
def repo():
    return InMemoryRepository()


def _user(email="alice@example.com"):
    return {"name": "Alice", "email": email, "age": 30}


def test_starts_empty(repo):
    assert repo.all_data == {}


def test_save_then_find(repo):
    data = _user()
    repo.save(data)
    assert repo.find_by_email("alice@example.com") == data


def test_find_missing_returns_none(repo):
    assert repo.find_by_email("nobody@example.com") is None


def test_duplicate_email_raises(repo):
    repo.save(_user())
    with pytest.raises(ValueError, match="duplicate email"):
        repo.save(_user())


def test_different_emails_coexist(repo):
    repo.save(_user("a@example.com"))
    repo.save(_user("b@example.com"))
    assert repo.find_by_email("a@example.com")["email"] == "a@example.com"
    assert repo.find_by_email("b@example.com")["email"] == "b@example.com"

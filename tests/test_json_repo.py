import json

import pytest

from repos.json_repo import JsonRepository


def _user(email="alice@example.com"):
    return {"name": "Alice", "email": email, "age": 30}


@pytest.fixture
def repo_path(tmp_path):
    return str(tmp_path / "users.json")


def test_missing_file_starts_empty(repo_path):
    repo = JsonRepository(repo_path)
    assert repo.all_data == {}
    assert repo.find_by_email("alice@example.com") is None


def test_save_writes_file(repo_path):
    repo = JsonRepository(repo_path)
    repo.save(_user())
    with open(repo_path) as f:
        on_disk = json.load(f)
    assert on_disk == {"alice@example.com": _user()}


def test_save_then_find(repo_path):
    repo = JsonRepository(repo_path)
    repo.save(_user())
    assert repo.find_by_email("alice@example.com") == _user()


def test_find_missing_returns_none(repo_path):
    repo = JsonRepository(repo_path)
    repo.save(_user())
    assert repo.find_by_email("ghost@example.com") is None


def test_duplicate_email_raises(repo_path):
    repo = JsonRepository(repo_path)
    repo.save(_user())
    with pytest.raises(ValueError, match="duplicate email"):
        repo.save(_user())


def test_data_persists_across_instances(repo_path):
    JsonRepository(repo_path).save(_user())
    reopened = JsonRepository(repo_path)
    assert reopened.find_by_email("alice@example.com") == _user()


def test_loads_existing_file(repo_path):
    with open(repo_path, "w") as f:
        json.dump({"bob@example.com": _user("bob@example.com")}, f)
    repo = JsonRepository(repo_path)
    assert repo.find_by_email("bob@example.com") == _user("bob@example.com")

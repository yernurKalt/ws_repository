import sqlite3

import pytest

from db.db import create_table_query
from repos.sqlite_repo import SqliteRepo


def _user(email="alice@example.com"):
    return {"name": "Alice", "email": email, "age": 30}


@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")
    connection.execute(create_table_query)
    connection.commit()
    yield connection
    connection.close()


@pytest.fixture
def repo(conn):
    return SqliteRepo(conn)


def test_save_then_find(repo):
    repo.save(_user())
    assert repo.find_by_email("alice@example.com") == _user()


def test_find_missing_returns_none(repo):
    assert repo.find_by_email("ghost@example.com") is None


def test_save_persists_to_connection(repo, conn):
    repo.save(_user())
    rows = conn.execute("SELECT name, email, age FROM users").fetchall()
    assert rows == [("Alice", "alice@example.com", 30)]


def test_multiple_users(repo):
    repo.save(_user("a@example.com"))
    repo.save(_user("b@example.com"))
    assert repo.find_by_email("a@example.com")["email"] == "a@example.com"
    assert repo.find_by_email("b@example.com")["email"] == "b@example.com"


def test_save_error_is_swallowed(conn, capsys):
    """A failing INSERT is caught and reported, not raised."""
    conn.execute("DROP TABLE users")
    repo = SqliteRepo(conn)
    repo.save(_user())  # table is gone -> sqlite3.Error caught internally
    assert "Error occured during saving the user" in capsys.readouterr().out


def test_close_closes_connection(repo, conn):
    repo._close()
    with pytest.raises(sqlite3.ProgrammingError):
        conn.execute("SELECT 1")

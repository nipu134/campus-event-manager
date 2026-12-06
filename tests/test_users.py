from unittest.mock import Mock
import pytest
from app.users import UserRepository, UserService


def make_service(existing=None):
    repo = Mock()
    repo.get_by_email.return_value = existing
    repo.add.return_value = 1
    return UserService(repo), repo


def test_register_hashes_password_and_returns_id():
    service, repo = make_service()
    assert service.register("Nipu", "nipu@ruet.ac.bd", "secret1") == 1
    stored_hash = repo.add.call_args[0][3]
    assert stored_hash != "secret1"


def test_register_rejects_duplicate_email():
    service, _ = make_service(existing={"id": 9})
    with pytest.raises(ValueError, match="already registered"):
        service.register("A", "a@x.com", "secret1")


@pytest.mark.parametrize("email,password,role", [
    ("bad-email", "secret1", "student"),
    ("a@x.com", "123", "student"),
    ("a@x.com", "secret1", "hacker"),
])
def test_register_validates_input(email, password, role):
    service, _ = make_service()
    with pytest.raises(ValueError):
        service.register("A", email, password, role)


def test_authenticate_success_and_failure(conn):
    service = UserService(UserRepository(conn))
    service.register("Nipu", "n@x.com", "secret1")
    assert service.authenticate("n@x.com", "secret1")["name"] == "Nipu"
    assert service.authenticate("n@x.com", "wrong") is None
    assert service.authenticate("nobody@x.com", "secret1") is None


def test_repository_roundtrip(conn):
    repo = UserRepository(conn)
    uid = repo.add("A", "a@x.com", "student", "hash")
    assert repo.get(uid)["email"] == "a@x.com"
    assert repo.get(999) is None

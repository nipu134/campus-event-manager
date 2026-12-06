from unittest.mock import Mock
import pytest
from app.events import EventRepository, EventService


def test_create_event_valid():
    repo = Mock()
    repo.add.return_value = 5
    assert EventService(repo).create("Tech Fest", "2026-12-20", 100, 50) == 5
    repo.add.assert_called_once_with("Tech Fest", "2026-12-20", 100, 50.0)


@pytest.mark.parametrize("title,date,capacity,fee", [
    ("", "2026-12-20", 10, 0),
    ("X", "20-12-2026", 10, 0),
    ("X", "2026-12-20", 0, 0),
    ("X", "2026-12-20", 10, -5),
])
def test_create_event_rejects_invalid_input(title, date, capacity, fee):
    with pytest.raises(ValueError):
        EventService(Mock()).create(title, date, capacity, fee)


def test_get_missing_event_raises():
    repo = Mock()
    repo.get.return_value = None
    with pytest.raises(LookupError):
        EventService(repo).get(1)


def test_repository_add_get_list(conn):
    repo = EventRepository(conn)
    eid = repo.add("Quiz", "2026-11-01", 30, 0.0)
    assert repo.get(eid)["title"] == "Quiz"
    assert [e["title"] for e in repo.list_all()] == ["Quiz"]

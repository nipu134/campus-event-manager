from unittest.mock import Mock
import pytest
from app.registration import (AuditLogObserver, NotificationObserver,
                              RegistrationRepository, RegistrationService)

USER = {"id": 1, "name": "A", "email": "a@x.com", "role": "student"}
EVENT = {"id": 2, "title": "Fest", "date": "2026-12-20", "capacity": 2, "fee": 100.0}


def build(count=0, user=USER, event=EVENT):
    users, events, regs = Mock(), Mock(), Mock()
    users.get.return_value = user
    events.get.return_value = event
    regs.count_for_event.return_value = count
    regs.add.return_value = 7
    regs.exists.return_value = False
    return RegistrationService(regs, users, events), regs


def test_register_applies_student_discount_and_saves():
    service, regs = build()
    result = service.register(1, 2)
    regs.add.assert_called_once_with(1, 2, 50.0)
    assert result == {"id": 7, "user_id": 1, "event_id": 2, "amount": 50.0}


def test_register_rejects_full_event():
    service, regs = build(count=2)
    with pytest.raises(ValueError, match="full"):
        service.register(1, 2)
    regs.add.assert_not_called()


def test_register_unknown_user_or_event():
    service, _ = build(user=None)
    with pytest.raises(LookupError):
        service.register(1, 2)
    service, _ = build(event=None)
    with pytest.raises(LookupError):
        service.register(1, 2)


def test_observers_are_notified_after_registration():
    service, _ = build()
    first, second = Mock(), Mock()
    service.attach(first)
    service.attach(second)
    service.register(1, 2)
    for obs in (first, second):
        obs.update.assert_called_once()
        assert obs.update.call_args[0][0] == "registered"


def test_notification_observer_sends_confirmation():
    notifier = Mock()
    NotificationObserver(notifier).update(
        "registered", {"user": USER, "event": EVENT, "amount": 50.0})
    message = notifier.send.call_args[0][1]
    assert "Fest" in message and "50.0" in message


def test_audit_observer_records_entries():
    audit = AuditLogObserver()
    audit.update("registered", {"user": USER, "event": EVENT, "amount": 50.0})
    assert audit.entries == ["registered: user 1 -> event 2"]


def test_repository_counts_and_lists(conn):
    conn.execute("INSERT INTO users VALUES (1,'A','a@x.com','student','h')")
    conn.execute("INSERT INTO events VALUES (2,'Fest','2026-12-20',5,10)")
    repo = RegistrationRepository(conn)
    repo.add(1, 2, 5.0)
    assert repo.count_for_event(2) == 1
    assert repo.list_for_event(2)[0]["amount"] == 5.0


def test_register_twice_raises_duplicate_error():
    from app.registration import DuplicateRegistrationError
    service, regs = build()
    regs.exists.return_value = True
    with pytest.raises(DuplicateRegistrationError):
        service.register(1, 2)
    regs.add.assert_not_called()

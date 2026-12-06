from unittest.mock import Mock
import pytest
from app.notifications import (ConsoleMailClient, EmailAdapter, InAppNotifier,
                               NotificationRepository, NotifierFactory)

USER = {"id": 1, "email": "a@x.com", "name": "A"}


def test_factory_creates_requested_channel(conn):
    factory = NotifierFactory(NotificationRepository(conn), Mock())
    assert isinstance(factory.create("inapp"), InAppNotifier)
    assert isinstance(factory.create("email"), EmailAdapter)


def test_factory_rejects_unknown_channel(conn):
    with pytest.raises(ValueError, match="unknown channel"):
        NotifierFactory(NotificationRepository(conn), Mock()).create("pigeon")


def test_email_adapter_translates_to_external_client_call():
    client = Mock()
    EmailAdapter(client).send(USER, "Welcome")
    client.send_mail.assert_called_once_with("a@x.com", "Campus Events", "Welcome")


def test_inapp_notifier_persists_message(conn):
    conn.execute("INSERT INTO users VALUES (1,'A','a@x.com','student','h')")
    repo = NotificationRepository(conn)
    InAppNotifier(repo).send(USER, "Hello")
    assert repo.list_for_user(1) == [{"id": 1, "user_id": 1, "channel": "inapp", "message": "Hello"}]


def test_console_mail_client_prints(capsys):
    ConsoleMailClient().send_mail("a@x.com", "S", "B")
    assert "a@x.com" in capsys.readouterr().out

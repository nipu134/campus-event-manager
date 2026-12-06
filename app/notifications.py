"""Notifications module.

Factory (creational): NotifierFactory builds the right notifier for a channel.
Adapter (structural): EmailAdapter makes a third-party mail client fit Notifier.
"""
from abc import ABC, abstractmethod


class NotificationRepository:
    def __init__(self, conn):
        self.conn = conn

    def add(self, user_id, channel, message):
        cur = self.conn.execute(
            "INSERT INTO notifications (user_id, channel, message) VALUES (?, ?, ?)",
            (user_id, channel, message),
        )
        self.conn.commit()
        return cur.lastrowid

    def list_for_user(self, user_id):
        rows = self.conn.execute(
            "SELECT * FROM notifications WHERE user_id = ? ORDER BY id", (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]


class Notifier(ABC):
    @abstractmethod
    def send(self, user, message):
        """Deliver message to user."""


class InAppNotifier(Notifier):
    def __init__(self, repo):
        self.repo = repo

    def send(self, user, message):
        self.repo.add(user["id"], "inapp", message)


class ConsoleMailClient:
    """Stand-in for a third-party mail library with its own interface."""

    def send_mail(self, to_address, subject, body):
        print(f"[mail] to={to_address} subject={subject} body={body}")


class EmailAdapter(Notifier):
    def __init__(self, mail_client):
        self.client = mail_client

    def send(self, user, message):
        self.client.send_mail(user["email"], "Campus Events", message)


class NotifierFactory:
    def __init__(self, repo, mail_client):
        self.repo = repo
        self.mail_client = mail_client

    def create(self, channel):
        if channel == "inapp":
            return InAppNotifier(self.repo)
        if channel == "email":
            return EmailAdapter(self.mail_client)
        raise ValueError(f"unknown channel: {channel}")

"""Registration module.

Observer (behavioral): RegistrationService is the subject; observers react
to a completed registration (send a confirmation, write an audit entry).
Strategy (behavioral): the amount comes from pricing.get_pricing_strategy.
"""
from app.pricing import get_pricing_strategy


class DuplicateRegistrationError(ValueError):
    """The user is already registered for this event."""


class RegistrationRepository:
    def __init__(self, conn):
        self.conn = conn

    def add(self, user_id, event_id, amount):
        cur = self.conn.execute(
            "INSERT INTO registrations (user_id, event_id, amount) VALUES (?, ?, ?)",
            (user_id, event_id, amount),
        )
        self.conn.commit()
        return cur.lastrowid

    def exists(self, user_id, event_id):
        return self.conn.execute(
            "SELECT 1 FROM registrations WHERE user_id = ? AND event_id = ?",
            (user_id, event_id),
        ).fetchone() is not None

    def count_for_event(self, event_id):
        return self.conn.execute(
            "SELECT COUNT(*) FROM registrations WHERE event_id = ?", (event_id,)
        ).fetchone()[0]

    def list_for_event(self, event_id):
        rows = self.conn.execute(
            "SELECT * FROM registrations WHERE event_id = ? ORDER BY id", (event_id,)
        ).fetchall()
        return [dict(r) for r in rows]


class NotificationObserver:
    def __init__(self, notifier):
        self.notifier = notifier

    def update(self, event_name, data):
        if event_name == "registered":
            message = (f"You are registered for {data['event']['title']} "
                       f"on {data['event']['date']}. Amount paid: {data['amount']}")
            self.notifier.send(data["user"], message)


class AuditLogObserver:
    def __init__(self):
        self.entries = []

    def update(self, event_name, data):
        self.entries.append(
            f"{event_name}: user {data['user']['id']} -> event {data['event']['id']}")


class RegistrationService:
    def __init__(self, reg_repo, user_repo, event_repo):
        self.reg_repo = reg_repo
        self.user_repo = user_repo
        self.event_repo = event_repo
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def _notify(self, event_name, data):
        for observer in self._observers:
            observer.update(event_name, data)

    def register(self, user_id, event_id):
        user = self.user_repo.get(user_id)
        event = self.event_repo.get(event_id)
        if user is None or event is None:
            raise LookupError("user or event not found")
        if self.reg_repo.exists(user_id, event_id):
            raise DuplicateRegistrationError("user already registered for this event")
        if self.reg_repo.count_for_event(event_id) >= event["capacity"]:
            raise ValueError("event is full")
        amount = get_pricing_strategy(user["role"]).price(event["fee"])
        reg_id = self.reg_repo.add(user_id, event_id, amount)
        self._notify("registered", {"user": user, "event": event, "amount": amount})
        return {"id": reg_id, "user_id": user_id, "event_id": event_id, "amount": amount}


def send_sms_confirmation(user, message):
    """Quick SMS shortcut (hard-coded channel check, bypasses NotifierFactory)."""
    if user.get("phone"):
        print(f"[sms] {user['phone']}: {message}")

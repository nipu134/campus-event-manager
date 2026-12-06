"""Events module: persistence and validation of campus events."""
from datetime import date


class EventRepository:
    def __init__(self, conn):
        self.conn = conn

    def add(self, title, event_date, capacity, fee):
        cur = self.conn.execute(
            "INSERT INTO events (title, date, capacity, fee) VALUES (?, ?, ?, ?)",
            (title, event_date, capacity, fee),
        )
        self.conn.commit()
        return cur.lastrowid

    def get(self, event_id):
        row = self.conn.execute("SELECT * FROM events WHERE id = ?", (event_id,)).fetchone()
        return dict(row) if row else None

    def list_all(self):
        rows = self.conn.execute("SELECT * FROM events ORDER BY date").fetchall()
        return [dict(r) for r in rows]


class EventService:
    def __init__(self, repo):
        self.repo = repo

    def create(self, title, event_date, capacity, fee=0):
        if not title:
            raise ValueError("title is required")
        try:
            date.fromisoformat(event_date)
        except (TypeError, ValueError):
            raise ValueError("date must be YYYY-MM-DD")
        if int(capacity) <= 0:
            raise ValueError("capacity must be positive")
        if float(fee) < 0:
            raise ValueError("fee cannot be negative")
        return self.repo.add(title, event_date, int(capacity), float(fee))

    def get(self, event_id):
        event = self.repo.get(event_id)
        if event is None:
            raise LookupError(f"event {event_id} not found")
        return event

    def list(self):
        return self.repo.list_all()
